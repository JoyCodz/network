#include <stdio.h>

int main()
{
    int frames, i, ack;

    printf("Enter the number of frames: ");
    scanf("%d", &frames);

    for(i = 1; i <= frames; i++)
    {
        printf("\nSending Frame %d...\n", i);

        printf("Enter ACK for Frame %d (1 = Received, 0 = Lost): ", i);
        scanf("%d", &ack);

        while(ack == 0)
        {
            printf("ACK Lost! Retransmitting Frame %d...\n", i);
            printf("Enter ACK for Frame %d (1 = Received, 0 = Lost): ", i);
            scanf("%d", &ack);
        }

        printf("ACK Received for Frame %d.\n", i);
    }

    printf("\nAll Frames Transmitted Successfully.\n");

    return 0;
}