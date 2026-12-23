# PSet 2: Caesar - anhduc777
# Encrypt text using Caesar cipher

#include <cs50.h>
#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(int argc, string argv[])
{
    // Make sure exactly one command-line arg is given
    if (argc != 2)
    {
        printf("Usage: ./caesar key\n");
        return 1;
    }

    // Make sure the key is a number
    int k = 0;
    for (int i = 0, n = strlen(argv[1]); i < n; i++)
    {
        if (!isdigit(argv[1][i]))
        {
            printf("Usage: ./caesar key\n");
            return 1;
        }
        k = k * 10 + (argv[1][i] - '0');
    }

    // Get string to encode
    string text = get_string("plaintext: ");
    printf("ciphertext: ");

    for (int i = 0, n = strlen(text); i < n; i++)
    {
        if (isalpha(text[i]))
        {
            char c = text[i];
            char base = isupper(c) ? 'A' : 'a';
            printf("%c", (char)(((c - base + k) % 26) + base));
        }
        else
            printf("%c", text[i]);
    }
    printf("\n");
}
