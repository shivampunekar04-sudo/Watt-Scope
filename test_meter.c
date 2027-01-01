#include "meter.h"
#include <assert.h>
#include <math.h>
int main(void){
    Meter m={0};
    Result r;
    assert(!read_ac(&m,&r));
    for (long k=0;k<65535;k++)
        assert(push(&m,k%2 ? INT16_MIN : INT16_MAX,INT16_MIN));
    assert(!push(&m,1,2));
    assert(read_ac(&m,&r) && isnan(r.pf) && r.watts==0);
    assert(fabs(r.volts-32.7675)<1e-7);
    m=(Meter){0};
    assert(push(&m,1500,-100) && push(&m,-500,900));
    assert(read_ac(&m,&r) && r.watts==-0.5 && r.pf==-1);
}
