# PSet 5: Speller - anhduc777
# Spell checker using a hash table

#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>

#define HASHTABLE_SIZE 524288

typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
} node;

node *hashtable[HASHTABLE_SIZE];
int word_count = 0;

unsigned int hash(const char *word)
{
    unsigned int hash_value = 0;
    for (int i = 0, n = strlen(word); i < n; i++)
    {
        hash_value = (hash_value << 2) ^ word[i];
    }
    return hash_value % HASHTABLE_SIZE;
}

bool load(const char *dictionary)
{
    FILE *file = fopen(dictionary, "r");
    if (file == NULL)
        return false;

    char word[LENGTH + 1];
    while (fscanf(file, "%s", word) != EOF)
    {
        node *n = malloc(sizeof(node));
        if (n == NULL)
            return false;

        strcpy(n->word, word);
        n->next = NULL;

        unsigned int index = hash(word);
        n->next = hashtable[index];
        hashtable[index] = n;
        word_count++;
    }

    fclose(file);
    return true;
}

int size(void)
{
    return word_count;
}

bool check(const char *word)
{
    unsigned int index = hash(word);
    node *cursor = hashtable[index];

    while (cursor != NULL)
    {
        if (strcasecmp(cursor->word, word) == 0)
            return true;
        cursor = cursor->next;
    }

    return false;
}

bool unload(void)
{
    for (int i = 0; i < HASHTABLE_SIZE; i++)
    {
        node *cursor = hashtable[i];
        while (cursor != NULL)
        {
            node *temp = cursor;
            cursor = cursor->next;
            free(temp);
        }
    }
    return true;
}
