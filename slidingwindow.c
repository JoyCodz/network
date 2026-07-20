#include <stdio.h>

int main()
{
    int frames, window, i, j;

    printf("Enter number of frames: ");
    scanf("%d", &frames);

    printf("Enter window size: ");
    scanf("%d", &window);

    for(i = 1; i <= frames; i += window)
    {
        printf("\nSending frames: ");

        for(j = i; j < i + window && j <= frames; j++)
        {
            printf("%d ", j);
        }

        printf("\nAcknowledgement received for frames: ");

        for(j = i; j < i + window && j <= frames; j++)
        {
            printf("%d ", j);
        }

        printf("\n");
    }

    printf("\nAll frames transmitted successfully.\n");

    return 0;
}
