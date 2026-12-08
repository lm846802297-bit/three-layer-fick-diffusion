#include <cmath>
#include <cfloat>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

static inline long double dn(long double x) { return std::nextafterl(x, -INFINITY); }
static inline long double up(long double x) { return std::nextafterl(x, INFINITY); }
static inline long double mul_dn(long double a,long double b) { return std::max((long double)0,dn(a*b)); }
static inline long double mul_up(long double a,long double b) { return up(a*b); }
static inline long double add_dn(long double a,long double b) { return std::max((long double)0,dn(a+b)); }
static inline long double add_up(long double a,long double b) { return up(a+b); }
static inline long double parse_lo(const std::string& s) { return dn(strtold(s.c_str(),nullptr)); }
static inline long double parse_hi(const std::string& s) { return up(strtold(s.c_str(),nullptr)); }

int main() {
    const int N=100;
    const long double dt=5.0e-7L;
    const size_t M=61002;
    const size_t j1lo=48985, j1hi=50100, j2lo=58985;
    std::ifstream fin("coefficients_100.txt");
    if(!fin){std::cerr<<"missing coefficients_100.txt\n";return 2;}
    std::vector<long double> pL(M,0),pU(M,0),cL(M),cU(M),nL(M),nU(M);
    pL[0]=pU[0]=1.0L;
    for(int stage=0;stage<N-1;stage++){
        int mode; std::string s[8];
        if(!(fin>>mode)){std::cerr<<"missing stage "<<stage<<"\n";return 3;}
        for(auto&v:s) if(!(fin>>v)){std::cerr<<"bad coefficient row\n";return 4;}
        long double atomL=parse_lo(s[0]),atomU=parse_hi(s[1]);
        long double weightL=parse_lo(s[2]),weightU=parse_hi(s[3]);
        long double zL=parse_lo(s[4]),zU=parse_hi(s[5]);
        long double fracL=parse_lo(s[6]),fracU=parse_hi(s[7]);
        long double omfL=std::max((long double)0,dn(1.0L-fracU));
        long double omfU=up(1.0L-fracL);
        long double omzL=std::max((long double)0,dn(1.0L-zU));
        long double omzU=up(1.0L-zL);
        long double prefL=mul_dn(weightL,omzL),prefU=mul_up(weightU,omzU);
        cL[0]=pL[0];cU[0]=pU[0];
        for(size_t k=1;k<M;k++){
            cL[k]=add_dn(pL[k],mul_dn(zL,cL[k-1]));
            cU[k]=add_up(pU[k],mul_up(zU,cU[k-1]));
        }
        nL[0]=add_dn(mul_dn(atomL,pL[0]),mul_dn(prefL,mul_dn(omfL,cL[0])));
        nU[0]=add_up(mul_up(atomU,pU[0]),mul_up(prefU,mul_up(omfU,cU[0])));
        for(size_t k=1;k<M;k++){
            long double vL=add_dn(mul_dn(omfL,cL[k]),mul_dn(fracL,cL[k-1]));
            long double vU=add_up(mul_up(omfU,cU[k]),mul_up(fracU,cU[k-1]));
            long double delayedL=mul_dn(prefL,vL),delayedU=mul_up(prefU,vU);
            nL[k]=add_dn(mul_dn(atomL,pL[k]),delayedL);
            nU[k]=add_up(mul_up(atomU,pU[k]),delayedU);
        }
        pL.swap(nL);pU.swap(nU);
    }
    long double cdfL=0,cdfU=0;
    long double v1L=0,v1U=0,v2L=0,v2U=0;
    for(size_t k=0;k<=j2lo;k++){
        cdfL=add_dn(cdfL,pL[k]);cdfU=add_up(cdfU,pU[k]);
        if(k==j1lo){v1L=cdfL;v1U=cdfU;}
        if(k==j1hi){v2L=cdfL;v2U=cdfU;}
    }
    std::cout<<std::setprecision(24);
    std::cout<<"LDBL_MANT_DIG="<<LDBL_MANT_DIG<<"\n";
    std::cout<<"grid_dt="<<dt<<" modes="<<N-1<<" bins="<<M<<"\n";
    std::cout<<"Fgrid_0p0244925_interval=["<<v1L<<","<<v1U<<"]\n";
    std::cout<<"Fgrid_0p02505_interval=["<<v2L<<","<<v2U<<"]\n";
    std::cout<<"Fgrid_0p0294925_interval=["<<cdfL<<","<<cdfU<<"]\n";
    return 0;
}
