#include <cmath>
#include <cfloat>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <vector>
#include <string>

int main(int argc,char**argv){
    const int N=3200;
    const long double dt=1.5625e-7L;
    const long double tmax=0.08L;
    const size_t M=(size_t)llroundl(tmax/dt);
    std::string dir = argc>1 ? argv[1] : ".";
    std::vector<long double> ell(N),r(N);
    {
        std::ifstream fe(dir+"/ell_longdouble.txt"), fr(dir+"/r_longdouble.txt");
        if(!fe||!fr){std::cerr<<"missing ell_longdouble.txt or r_longdouble.txt\n";return 2;}
        for(int i=0;i<N;i++) if(!(fe>>ell[i]) || !(fr>>r[i])) {std::cerr<<"bad spectral input at "<<i<<"\n";return 3;}
    }
    std::vector<long double> p(M,0.0L),c(M,0.0L),pn(M,0.0L);
    p[0]=1.0L;
    for(int n=1;n<N;n++){
        const long double rate=r[n],other=ell[n];
        const long double atom=rate/other,weight=1.0L-atom;
        const long double z=expl(-rate*dt);
        long double frac=(1.0L/rate-dt/expm1l(rate*dt))/dt;
        if(frac<0.0L) frac=0.0L;
        if(frac>1.0L) frac=1.0L;
        c[0]=p[0];
        for(size_t k=1;k<M;k++) c[k]=p[k]+z*c[k-1];
        pn[0]=atom*p[0]+weight*(1.0L-z)*(1.0L-frac)*c[0];
        for(size_t k=1;k<M;k++)
            pn[k]=atom*p[k]+weight*(1.0L-z)*((1.0L-frac)*c[k]+frac*c[k-1]);
        p.swap(pn);
    }
    std::vector<long double> cdf(M);
    long double acc=0.0L;
    for(size_t k=0;k<M;k++){acc+=p[k];cdf[k]=acc;}
    auto F=[&](long double x)->long double{
        if(x<0.0L) return 0.0L;
        size_t j=(size_t)floorl(x/dt);
        if(j>=M) return cdf[M-1];
        return cdf[j];
    };
    std::cout<<std::setprecision(24);
    std::cout<<"LDBL_MANT_DIG "<<LDBL_MANT_DIG<<"\n";
    std::cout<<"mass_to_0p08 "<<acc<<"\n";
    std::cout<<"Fgrid_0p02448 "<<F(0.02448L)<<"\n";
    std::cout<<"Fgrid_0p02552 "<<F(0.02552L)<<"\n";
    std::cout<<"Fgrid_0p02948 "<<F(0.02948L)<<"\n";
    std::cout<<"Fgrid_0p03052 "<<F(0.03052L)<<"\n";
    std::cout<<"FR_increment_grid "<<F(0.02948L)-F(0.02552L)<<"\n";
    return 0;
}
