/* Sonda de aula: observa únicamente identidad, NNP y flag raíz de su proceso. */
#include <stdio.h>
#include <unistd.h>
#include <sys/prctl.h>
#include <sys/statvfs.h>
int main(void) {
    struct statvfs fs;
    int root_flag = statvfs("/", &fs);
    int nnp = prctl(PR_GET_NO_NEW_PRIVS, 0L, 0L, 0L, 0L);
    printf("uid_no_root=%d gid_no_root=%d nnp=%d root_ro=%d\n",
           geteuid() != 0, getegid() != 0, nnp == 1,
           root_flag == 0 && (fs.f_flag & ST_RDONLY) != 0);
    return 0;
}
