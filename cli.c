#include "meter.h"
#include <stdio.h>
#include <stdlib.h>
#include <errno.h>

static int16_t field(char **s, char separator){
    char *end;
    errno=0;
    long x=strtol(*s,&end,10);
    if(errno || end==*s || *end!=separator || x<INT16_MIN || x>INT16_MAX)
        exit(2);
    *s=end+1;
    return (int16_t)x;
}
int main(void){
    Meter m={0};
    Result r;
    char line[80];
    while(fgets(line,sizeof line,stdin)){
        char *s=line;
        int16_t v=field(&s,',');
        int16_t i=field(&s,'\n');
        if(!push(&m,v,i)) return 2;
    }
    if(ferror(stdin) || !read_ac(&m,&r)) return 2;
    puts("volts,amps,watts,va,pf");
    printf("%.10f,%.10f,%.10f,%.10f,%.10f\n",r.volts,r.amps,r.watts,r.va,r.pf);
}
