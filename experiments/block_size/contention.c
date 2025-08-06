#define _GNU_SOURCE
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sched.h>
#include <pthread.h>
#include <sys/mman.h>

//! ---- Variables ---- !//
#define ITS 100000
#define THREAD1_CPU 1
#define THREAD2_CPU 9
#define VIC_MASK 0xFFF

char err_msg[] = "Invalid arguments, proper use: [victim setting] [attacker setting]\n\nVictim and Attacker Options:\nw - Writes\nr - Reads\nf - Flushes\n";
char vic_setting;
char att_setting;
u_int32_t OFFSET = 0x123;
u_int32_t NUM;

//! ---- ASM Functions ---- !//
static inline __attribute__((always_inline)) void mfence() {
	asm volatile("mfence\n");
}

static inline __attribute__((always_inline)) uint64_t rdtsc_begin() {
        uint64_t a, d;
        asm volatile(
			"mfence\n\t"
			"CPUID\n\t"
			"RDTSCP\n\t"
			"mov %%rdx, %0\n\t"
			"mov %%rax, %1\n\t"
			"mfence\n\t"
			: "=r" (d), "=r" (a)
			:
			: "%rax", "%rbx", "%rcx", "%rdx");
        a = (d << 32) | a;
        return a;
}

static inline __attribute__((always_inline)) uint64_t rdtsc_end() {
        uint64_t a, d;
        asm volatile(
			"mfence\n\t"
			"RDTSCP\n\t"
			"mov %%rdx, %0\n\t"
			"mov %%rax, %1\n\t"
			"CPUID\n\t"
			"mfence\n\t"
			: "=r" (d), "=r" (a)
			:
			: "%rax", "%rbx", "%rcx", "%rdx");
        a = (d << 32) | a;
        return a;
}

static inline __attribute__((always_inline)) void writes(void *ptr) {
    asm volatile (
        "mov %%r14, 0x0000(%0)\n\t"
        :
        : "r" (ptr)
        : 
    );
}

static inline __attribute__((always_inline)) void reads(void *ptr) {
    asm volatile (
        "mov 0x0000(%0), %%r15\n\t"
        :
        : "r" (ptr)
        : 
    );
}

//! ---- Utility Functions ---- !//
void thread_setup(int core) {
	cpu_set_t cpuset;
	CPU_ZERO(&cpuset);
	CPU_SET(core, &cpuset);
	pthread_t thread;
	thread = pthread_self();
	int ret = pthread_setaffinity_np(thread, sizeof(cpu_set_t), &cpuset);
	if (ret != 0) {
		fprintf(stderr, "pthread_setaffinity_np() failed\n");
		exit(EXIT_FAILURE);
	}
}

void* get_instruction(char setting) {
	switch (setting) {
		case 'w':
			return writes;
		case 'r':
			return reads;
		default: 
			printf("%s", err_msg);
			exit(EXIT_SUCCESS);
	}
}

//! ---- Threads ---- !//
void *attacker(void *args) {
	// Setup
	thread_setup(THREAD1_CPU); // Put on same physical core
	void (*instruction)(void*) = get_instruction(att_setting); // Testing instruction passed by inline options

    unsigned char* mem1 = (unsigned char *)mmap(NULL, 512 * 4096, 
        PROT_READ | PROT_WRITE,
        MAP_ANONYMOUS | MAP_PRIVATE | MAP_POPULATE, -1, 0);
    memset(mem1, 0x80, 512 * 4096);

	// Timing Instructions on the Same and Different Offsets to the Victim
	uint64_t start, end;
	unsigned char *ptr_diff = mem1 + 0xABCD; // Different address as victim
	unsigned char *ptr_lm = mem1 + OFFSET; // Same lower 12 bits as victim

	for (int i = 0; i < ITS; i++) {
		start = rdtsc_begin();
		#pragma GCC unroll 1000
		for (int i = 0; i < NUM; i++) {
			instruction(ptr_diff + (i << 12));
		}
		end = rdtsc_end();
		printf("%lf\n", (float)(end - start) / NUM);
	}

	printf("|<END>|\n"); // Separater for data processing

	for (int i = 0; i < ITS; i++) {
		// Should be slow if theres contention
		start = rdtsc_begin();
		#pragma GCC unroll 1000
		for (int i = 0; i < NUM; i++) {
			instruction(ptr_lm + (i << 12));
		}
		end = rdtsc_end();
		printf("%lf\n", (float)(end - start) / NUM);
	}
}

void *victim(void *args) {
	thread_setup(THREAD2_CPU); // Put on same physical core
	void (*instruction)(void*) = get_instruction(vic_setting);  // Testing instruction passed by inline options
	// Timing Instructions on the Same and Different Offsets to the Victim
    unsigned char* mem2 = (unsigned char *)mmap(NULL, 512 * 4096, 
        PROT_READ | PROT_WRITE,
        MAP_ANONYMOUS | MAP_PRIVATE | MAP_POPULATE, -1, 0);
    memset(mem2, 0x80, 512 * 4096);
	// Forever Running Instructions in Victim Thread
	unsigned char *ptr = mem2 + OFFSET;	
	mfence();
	while(1) {
		#pragma GCC unroll 300
		for (int i = 0; i < NUM; i++) {
			instruction(ptr + (i << 12));
		}
	}
}

//! ---- Main ---- !//
int main(int argc, char **argv[]) {
	// Parameter Processing //
	if (argc != 4) {
		printf("%s", err_msg);
		return EXIT_SUCCESS;
	} else {
		vic_setting = (char)argv[1][0];
		att_setting = (char)argv[2][0];
		NUM = atoi(argv[3]);
	}

	// Launching Threads
	pthread_t victim_thread, attacker_thread;
	
	pthread_create(&victim_thread, NULL, victim, NULL);
	pthread_create(&attacker_thread, NULL, attacker, NULL);
	
	pthread_join(attacker_thread, NULL);
	pthread_cancel(victim_thread);

	return EXIT_SUCCESS;
}
