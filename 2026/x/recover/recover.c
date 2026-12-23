# PSet 4: Recover - anhduc777
# Recover JPEGs from raw memory card data

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef uint8_t BYTE;

int main(int argc, char *argv[])
{
    if (argc != 2)
    {
        printf("Usage: ./recover image\n");
        return 1;
    }

    FILE *card = fopen(argv[1], "r");
    if (card == NULL)
    {
        printf("Could not open file.\n");
        return 1;
    }

    BYTE buffer[512];
    FILE *img = NULL;
    char filename[8];
    int jpeg_count = 0;
    bool found_first = false;

    while (fread(buffer, 512, 1, card) == 1)
    {
        if (buffer[0] == 0xff && buffer[1] == 0xd8 &&
            buffer[2] == 0xff && (buffer[3] == 0xe0 || buffer[3] == 0xe1))
        {
            if (found_first)
                fclose(img);

            sprintf(filename, "%03d.jpg", jpeg_count);
            img = fopen(filename, "w");
            if (img == NULL)
            {
                fclose(card);
                return 1;
            }

            fwrite(buffer, 512, 1, img);
            jpeg_count++;
            found_first = true;
        }
        else if (found_first && img != NULL)
        {
            fwrite(buffer, 512, 1, img);
        }
    }

    if (img != NULL)
        fclose(img);
    fclose(card);
    printf("Recovered %d JPEG files.\n", jpeg_count);
    return 0;
}
