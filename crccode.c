#include<stdio.h>
#include<string.h>

int main()
{
    char data[30], gen[10], temp[30], received[30];
    int i, j, datalen, genlen, error;

    printf("Enter data bits: ");
    scanf("%s", data);

    printf("Enter generator bits: ");
    scanf("%s", gen);

    datalen = strlen(data);
    genlen = strlen(gen);

    for(i = 0; i < genlen - 1; i++)
        data[datalen + i] = '0';

    data[datalen + genlen - 1] = '\0';

    strcpy(temp, data);

    for(i = 0; i < datalen; i++)
    {
        if(temp[i] == '1')
        {
            for(j = 0; j < genlen; j++)
            {
                temp[i + j] = (temp[i + j] == gen[j]) ? '0' : '1';
            }
        }
    }

    printf("\nCRC: ");
    for(i = datalen; i < datalen + genlen - 1; i++)
        printf("%c", temp[i]);

    for(i = datalen; i < datalen + genlen - 1; i++)
        data[i] = temp[i];

    data[datalen + genlen - 1] = '\0';

    printf("\nTransmitted Data : %s\n", data);

    printf("\nEnter received data : ");
    scanf("%s", received);

    strcpy(temp, received);

    for(i = 0; i < strlen(received) - genlen + 1; i++)
    {
        if(temp[i] == '1')
        {
            for(j = 0; j < genlen; j++)
            {
                temp[i + j] = (temp[i + j] == gen[j]) ? '0' : '1';
            }
        }
    }

    error = 0;

    for(i = strlen(received) - genlen + 1;
        i < strlen(received);
        i++)
    {
        if(temp[i] != '0')
        {
            error = 1;
            break;
        }
    }

    if(error)
        printf("Error detected in received data\n");
    else
        printf("No Error detected\n");

    return 0;
}
