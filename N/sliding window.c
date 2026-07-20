#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main() {
    int frames, windowSize;

    printf("Enter number of frames: ");
    scanf("%d", &frames);

    printf("Enter window size: ");
    scanf("%d", &windowSize);

    srand(time(0));  // seed random generator

    int sent = 0;

    while (sent < frames) {
        printf("\nSending frames: ");

        int i;
        int ackCount = 0;

        for (i = sent; i < sent + windowSize && i < frames; i++) {
            printf("%d ", i);

            int success = rand() % 2; // 0 = lost, 1 = received

            if (success) {
                printf("(ACK) ");
                ackCount++;
            } else {
                printf("(LOST) ");
                break; // Go-Back-N stops at first loss
            }
        }

        if (ackCount == 0) {
            printf("\nNo frames acknowledged. Resending...\n");
        } else {
            printf("\n%d frames acknowledged.\n", ackCount);
            sent += ackCount;
        }
    }

    printf("\nAll frames sent successfully!\n");

    return 0;
}