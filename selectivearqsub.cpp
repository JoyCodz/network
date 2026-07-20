#include <stdio.h>

int main()
{
    int frames, window;
    int ack[100];
    int i, j;

    printf("===== Selective Repeat ARQ =====\n");

    printf("Enter Total Number of Frames: ");
    scanf("%d", &frames);

    printf("Enter Window Size: ");
    scanf("%d", &window);

    // Initially all frames are not acknowledged
    for(i = 1; i <= frames; i++)
        ack[i] = 0;

    for(i = 1; i <= frames; i += window)
    {
        printf("\n---------------------------------\n");
        printf("Sending Frames: ");

        for(j = i; j < i + window && j <= frames; j++)
        {
            printf("%d ", j);
        }

        printf("\n");

        // Receive ACK for each frame
        for(j = i; j < i + window && j <= frames; j++)
        {
            if(ack[j] == 0)
            {
                int status;

                printf("Frame %d received? (1 = Yes, 0 = No): ", j);
                scanf("%d", &status);

                if(status == 1)
                {
                    ack[j] = 1;
                    printf("ACK Received for Frame %d\n", j);
                }
                else
                {
                    printf("Frame %d Lost.\n", j);
                }
            }
        }

        // Retransmit only lost frames
        printf("\nRetransmitting Lost Frames...\n");

        for(j = i; j < i + window && j <= frames; j++)
        {
            if(ack[j] == 0)
            {
                printf("Retransmitting Frame %d\n", j);

                ack[j] = 1;

                printf("ACK Received for Frame %d\n", j);
            }
        }
    }

    printf("\n=================================\n");
    printf("All Frames Successfully Transmitted.\n");

    return 0;
}