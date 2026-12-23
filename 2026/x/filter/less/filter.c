# PSet 4: Filer (Less) - anhduc777
# Sort files by extension

#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dirent.h>
#include <sys/stat.h>

int main(int argc, char *argv[])
{
    if (argc != 2)
    {
        printf("Usage: ./filer directory\n");
        return 1;
    }
    
    DIR *dir = opendir(argv[1]);
    if (dir == NULL)
    {
        printf("Could not open directory.\n");
        return 1;
    }
    
    struct dirent *entry;
    while ((entry = readdir(dir)) != NULL)
    {
        if (strcmp(entry->d_name, ".") == 0 || strcmp(entry->d_name, "..") == 0)
            continue;
        
        char fullpath[1024];
        snprintf(fullpath, sizeof(fullpath), "%s/%s", argv[1], entry->d_name);
        
        struct stat st;
        stat(fullpath, &st);
        
        if (S_ISDIR(st.st_mode))
            continue;
        
        if (entry->d_name[0] == '.')
            continue;
        
        char *ext = strrchr(entry->d_name, '.');
        if (ext == NULL)
        {
            char newpath[1024];
            snprintf(newpath, sizeof(newpath), "extensions/%s", entry->d_name);
            rename(fullpath, newpath);
        }
        else
        {
            char newpath[1024];
            char ext_lower[10];
            int i = 0;
            for (char *p = ext + 1; *p; p++)
                ext_lower[i++] = tolower(*p);
            ext_lower[i] = '\0';
            snprintf(newpath, sizeof(newpath), "extensions/%s.%s", entry->d_name, ext_lower);
            rename(fullpath, newpath);
        }
    }
    
    closedir(dir);
    return 0;
}
