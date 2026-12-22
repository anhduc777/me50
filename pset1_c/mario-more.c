# PSet 1: Mario (More Comfortable) - anhduc777
# Print a full pyramid

#include <cs50.h>
#include <stdio.h>

int main(void)
{
    int height;
    do
    {
        printf("Height: ");
        height = get_int();
    }
    while (height < 1 || height > 8);

    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < height - i - 1; j++)
            printf(" ");
        for (int j = 0; j <= i; j++)
            printf("#");
        printf("  ");
        for (int j = 0; j <= i; j++)
            printf("#");
        printf("\n");
    }
}
