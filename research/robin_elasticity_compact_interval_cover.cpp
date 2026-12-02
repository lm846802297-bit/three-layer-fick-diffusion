#include <boost/numeric/interval.hpp>
#include <boost/numeric/interval/rounded_transc.hpp>
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <mutex>
#include <queue>
#include <string>
#include <thread>
#include <vector>
#include <atomic>
#include <cstdlib>

using namespace boost::numeric;
using I = interval<long double, interval_lib::policies<interval_lib::save_state<interval_lib::rounded_transc_std<long double, interval_lib::rounded_arith_std<long double>>>, interval_lib::checking_strict<long double>>>;

static inline long double down(long double x){ return std::nextafterl(x,-std::numeric_limits<long double>::infinity()); }
static inline long double up(long double x){ return std::nextafterl(x,std::numeric_limits<long double>::infinity()); }
static I dec(const char* s){ long double x=std::strtold(s,nullptr); return I(down(x),up(x)); }
static I seg(const char* a,const char* b){ return I(lower(dec(a)),upper(dec(b))); }
static I rat(long long n,long long d=1){ return I((long double)n)/I((long double)d); }
static long double absup(const I& x){ return std::max(std::fabsl(lower(x)),std::fabsl(upper(x))); }
static I absupI(const I& x){ return I(0,up(absup(x))); }
static I radI(long double r){ return I(-up(r),up(r)); }

struct C { I re,im; C():re(0),im(0){} C(const I&r,const I&i=I(0)):re(r),im(i){} };
static C operator+(const C&a,const C&b){return C(a.re+b.re,a.im+b.im);}
static C operator-(const C&a,const C&b){return C(a.re-b.re,a.im-b.im);}
static C operator-(const C&a){return C(-a.re,-a.im);}
static C operator*(const C&a,const C&b){return C(a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re);}
static C operator/(const C&a,const C&b){I den=square(b.re)+square(b.im);return C((a.re*b.re+a.im*b.im)/den,(a.im*b.re-a.re*b.im)/den);}
static C cexp(const C&z){I e=exp(z.re);return C(e*cos(z.im),e*sin(z.im));}
static C clogc(const C&z){if(lower(z.re)<=0)throw std::runtime_error("complex logarithm box has nonpositive real part");I den=square(z.re)+square(z.im);return C(log(den)/I(2),atan(z.im/z.re));}

template<class T> struct D { T v,dt,du; D():v(),dt(),du(){} D(const T&x):v(x),dt(),du(){} D(const T&x,const T&t,const T&u):v(x),dt(t),du(u){} };
template<class T> static D<T> operator+(const D<T>&a,const D<T>&b){return D<T>(a.v+b.v,a.dt+b.dt,a.du+b.du);}
template<class T> static D<T> operator-(const D<T>&a,const D<T>&b){return D<T>(a.v-b.v,a.dt-b.dt,a.du-b.du);}
template<class T> static D<T> operator-(const D<T>&a){return D<T>(-a.v,-a.dt,-a.du);}
template<class T> static D<T> operator*(const D<T>&a,const D<T>&b){return D<T>(a.v*b.v,a.dt*b.v+a.v*b.dt,a.du*b.v+a.v*b.du);}
template<class T> static D<T> operator/(const D<T>&a,const D<T>&b){T q=a.v/b.v;return D<T>(q,(a.dt-q*b.dt)/b.v,(a.du-q*b.du)/b.v);}
static D<C> dexp(const D<C>&a){C e=cexp(a.v);return D<C>(e,e*a.dt,e*a.du);}
static D<C> dlog(const D<C>&a){C l=clogc(a.v);return D<C>(l,a.dt/a.v,a.du/a.v);}
static D<C> asComplex(const D<I>&x,const I&y){return D<C>(C(x.v,y),C(x.dt,I(0)),C(x.du,I(0)));}
static D<C> asComplex(const D<I>&x){return D<C>(C(x.v,I(0)),C(x.dt,I(0)),C(x.du,I(0)));}
static D<I> realD(const D<C>&x){return D<I>(x.v.re,x.dt.re,x.du.re);}

static const I DX=rat(7,22), DELTA=rat(2,11);
static const I L=seg("14.2330872273","14.2330872276");
static const I B=square(seg("4.57785945620680872","4.57785945620680874"));
static const I GROUND=seg("5.85153416378","5.85153416390");
static const I PI=dec("3.1415926535897932384626433832795028841971");
static const I SQRTPI=sqrt(PI);
static const I R45=rat(4,5), R4=I(4), R165=rat(16,5), R911=rat(9,11), R13=rat(1,3);
static const I L1=rat(5,33), L2=rat(16,33);
struct Node{I y,w;};
static const std::array<Node,209> NODES=[](){std::array<Node,209>a{};for(int j=0;j<=208;++j){I y=rat(j,26);I w=I(j==0?1:2)*exp(-y*y)/(SQRTPI*I(26));a[j]=Node{y,w};}return a;}();

static D<C> reflection(const I&length,const D<C>&p,const D<C>&speed){return dexp((D<C>(C(-length,I(0)))*p)/speed);}
static D<C> cdfFactor(const D<I>&theta,const D<C>&p,const D<I>&speed){
    D<C> one(C(I(1),I(0))),r45(C(R45,I(0))),r4(C(R4,I(0))),r165(C(R165,I(0))),r911(C(R911,I(0))),r13(C(R13,I(0)));
    D<C> h=asComplex(speed)/p,h2=h*h,w=(one-r45*h)/(one+r45*h),v=(one-r4*h)/(one+r4*h);
    D<C> e1=reflection(L1,p,asComplex(speed)),e2=reflection(L2,p,asComplex(speed)),e3=reflection(I(1),p,asComplex(speed));
    D<C> x=w*e1,n1=one-r911*x,v2=(x-r911)/n1*e2;
    D<C> lz=dlog(one-r165*h/(one+r4*h))+dlog(one+D<C>(C(B-L,I(0)))*h2/(one+D<C>(C(L,I(0)))*h2))+dlog(one-r911*x)+dlog(one+v2)-dlog(one-v*e3);
    D<C> nfull=n1*(one+v2/D<C>(C(I(3),I(0))))*(one-(r13+v2)/(one+v2/D<C>(C(I(3),I(0))))*v*e3);
    D<C> xf=(one+D<C>(C(GROUND,I(0)))*h2)*(one+v*e3)/((one+r45*h)*(one+D<C>(C(B,I(0)))*h2)*nfull);
    return dexp(asComplex(theta)*lz)*xf;
}

static std::array<D<I>,4> quadrature(const D<I>&theta,const D<I>&u){
    D<I> d=D<I>(DX)+theta*D<I>(DELTA),speed=d/(D<I>(I(2))*u);
    std::array<D<I>,4> J={D<I>(I(1)),D<I>(rat(-1,2)),D<I>(rat(3,4))-D<I>(I(2))*u*u,D<I>(rat(-15,8))+D<I>(I(9))*u*u};
    for(int j=0;j<=208;++j){
        const I&y=NODES[j].y;const I&weight=NODES[j].w;
        D<C> p=asComplex(u,y),factor=cdfFactor(theta,p,speed),inc=(factor-D<C>(C(I(1),I(0))))*D<C>(C(weight,I(0)));
        D<C> centered(C(-y*y,I(2)*u.v*y),C(I(0),I(2)*u.dt*y),C(I(0),I(2)*u.du*y)),powc(C(I(1),I(0)));
        for(int k=0;k<4;++k){J[k]=J[k]+realD(inc*powc);powc=powc*centered;}
    }
    return J;
}

struct Aff{I c,a,b;long double r;Aff():c(0),a(0),b(0),r(0){}Aff(const I&C0,const I&A,const I&B0,long double R):c(C0),a(A),b(B0),r(R){}I range()const{return c+a*I(-1,1)+b*I(-1,1)+radI(r);}};
static Aff operator+(const Aff&x,const Aff&y){return Aff(x.c+y.c,x.a+y.a,x.b+y.b,x.r+y.r);}
static Aff operator-(const Aff&x){return Aff(-x.c,-x.a,-x.b,x.r);}
static Aff operator-(const Aff&x,const Aff&y){return x+(-y);}
static Aff operator*(const Aff&x,const Aff&y){
    I c=x.c*y.c,a=x.c*y.a+y.c*x.a,b=x.c*y.b+y.c*x.b;
    I r=absupI(x.c)*I(y.r)+absupI(y.c)*I(x.r)+(absupI(x.a)+absupI(x.b))*I(y.r)+(absupI(y.a)+absupI(y.b))*I(x.r)+I(x.r*y.r)+absupI(x.a)*absupI(y.a)+absupI(x.b)*absupI(y.b)+absupI(x.a)*absupI(y.b)+absupI(x.b)*absupI(y.a);
    return Aff(c,a,b,up(upper(r)));
}
static Aff reciprocal(const Aff&x){
    I rg=x.range();if(lower(rg)<=0&&upper(rg)>=0)throw std::runtime_error("affine denominator crosses zero");
    long double cmin=std::min(std::fabsl(lower(x.c)),std::fabsl(upper(x.c))),m=std::min(std::fabsl(lower(rg)),std::fabsl(upper(rg)));
    if(cmin<=0||m<=0)throw std::runtime_error("reciprocal lower bound failed");
    I c=I(1)/x.c,a=-x.a/(x.c*x.c),b=-x.b/(x.c*x.c);
    long double D=upper(absupI(x.a)+absupI(x.b))+x.r,R=x.r/(cmin*cmin)+(D*D)/(cmin*cmin*m);
    return Aff(c,a,b,up(R));
}
static Aff operator/(const Aff&x,const Aff&y){return x*reciprocal(y);}
static Aff constant(long double x){return Aff(I(x),I(0),I(0),0);}
static std::array<I,3> cumulants(const std::array<Aff,4>&J){
    Aff m1=J[1]/J[0],m2=J[2]/J[0],m3=J[3]/J[0],k2=m2-m1*m1,k3=m3-constant(3)*m1*m2+constant(2)*m1*m1*m1,e=k3/(-k2);
    return {k2.range(),k3.range(),e.range()};
}

struct Box{long double ta,tb,ua,ub;int depth;};
struct Stats{long long accepted=0,skipped=0,leaves=0;long double margin=1e99;};
static bool acceptedBox(const Box&b,long double&margin){
    I th(b.ta,b.tb),u(b.ua,b.ub),ureq=(DX+th*DELTA)/(I(2)*sqrt(dec("0.025")));
    if(upper(u)<lower(ureq))return false;
    I tm((b.ta+b.tb)/2),um((b.ua+b.ub)/2);
    auto Jc=quadrature(D<I>(tm),D<I>(um)),Jd=quadrature(D<I>(th,I(1),I(0)),D<I>(u,I(0),I(1)));
    std::array<Aff,4> J;long double rt=(b.tb-b.ta)/2,ru=(b.ub-b.ua)/2;
    for(int k=0;k<4;++k)J[k]=Aff(Jc[k].v,Jd[k].dt*I(rt),Jd[k].du*I(ru),1.2e-6L);
    auto c=cumulants(J);
    if(lower(J[0].range())>0&&upper(c[0])<0&&lower(c[1])>0&&lower(c[2])>2.9L&&upper(c[2])<3.2L){margin=std::min(lower(c[2])-2.9L,3.2L-upper(c[2]));return true;}
    return false;
}
static void processBox(const Box&b,Stats&st,int maxdepth){
    I th(b.ta,b.tb),u(b.ua,b.ub),ureq=(DX+th*DELTA)/(I(2)*sqrt(dec("0.025")));
    if(upper(u)<lower(ureq)){st.skipped++;return;}
    long double m=0;
    try{if(acceptedBox(b,m)){st.accepted++;st.leaves++;st.margin=std::min(st.margin,m);return;}}catch(const std::exception&){}
    if(b.depth>=maxdepth){st.leaves++;return;}
    long double tw=b.tb-b.ta,uw=(b.ub-b.ua)/((b.ua+b.ub)/2);
    if(tw>=uw){long double mid=(b.ta+b.tb)/2;processBox(Box{b.ta,mid,b.ua,b.ub,b.depth+1},st,maxdepth);processBox(Box{mid,b.tb,b.ua,b.ub,b.depth+1},st,maxdepth);}
    else{long double mid=(b.ua+b.ub)/2;processBox(Box{b.ta,b.tb,b.ua,mid,b.depth+1},st,maxdepth);processBox(Box{b.ta,b.tb,mid,b.ub,b.depth+1},st,maxdepth);}
}

int main(int argc,char**argv){
    I aa=rat(1,3),strip=I(2*10000*pow(20,10))*exp(aa*aa+rat(1,16));
    I alias=I(2)*strip/(exp(I(2)*PI*aa*I(26))-I(1)),tail=I(2*10000*pow(20,10))*exp(I(-60))/(I(31)/I(2)),quaderr=alias+tail;
    if(upper(quaderr)>1.2e-6L){std::cerr<<"quadrature error bound exceeds 1.2e-6\n";return 2;}
    int nt=argc>1?std::atoi(argv[1]):8,nu=argc>2?std::atoi(argv[2]):16,md=argc>3?std::atoi(argv[3]):12;
    long double umin=argc>4?std::strtold(argv[4],nullptr):1.0L,umax=argc>5?std::strtold(argv[5],nullptr):4.0L;
    long double tmin=argc>6?std::strtold(argv[6],nullptr):0.0L,tmax=argc>7?std::strtold(argv[7],nullptr):1.0L;
    std::vector<Box>tasks;
    for(int i=0;i<nt;++i)for(int j=0;j<nu;++j){
        long double ta=tmin+(tmax-tmin)*i/nt,tb=tmin+(tmax-tmin)*(i+1)/nt,ua=umin+(umax-umin)*j/nu,ub=umin+(umax-umin)*(j+1)/nu;
        tasks.push_back(Box{ta,tb,ua,ub,0});
    }
    std::atomic<size_t>next{0};std::mutex mtx;Stats total;int nthreads=5;
    auto worker=[&](){Stats local;while(true){size_t i=next.fetch_add(1);if(i>=tasks.size())break;processBox(tasks[i],local,md);}std::lock_guard<std::mutex>lk(mtx);total.accepted+=local.accepted;total.skipped+=local.skipped;total.leaves+=local.leaves;total.margin=std::min(total.margin,local.margin);};
    std::vector<std::thread>pool;for(int i=0;i<nthreads;++i)pool.emplace_back(worker);for(auto&t:pool)t.join();
    std::cout<<std::setprecision(18)<<"THETA_RANGE ["<<tmin<<","<<tmax<<"]\n"
      <<"U_RANGE ["<<umin<<","<<umax<<"]\n"
      <<"INITIAL_GRID "<<nt<<" x "<<nu<<"\nMAX_DEPTH "<<md<<"\n"
      <<"INTERVAL_ENGINE Boost.Interval long double; mantissa_bits "<<std::numeric_limits<long double>::digits<<"\n"
      <<"QUADRATURE_STEP 1/26; NODES 209\nCDF_MOMENT_ERROR_BOUND "<<upper(quaderr)<<"\nCDF_MOMENT_ERROR_RADIUS 1.2e-6\n"
      <<"INITIAL_BOXES "<<tasks.size()<<"\nACCEPTED_TERMINAL_BOXES "<<total.accepted<<"\n"
      <<"SKIPPED_BOXES_OUTSIDE_WEDGE "<<total.skipped<<"\nTERMINAL_LEAVES "<<total.leaves<<"\n"
      <<"UNRESOLVED_TERMINAL_BOXES "<<(total.leaves-total.accepted)<<"\nMINIMUM_RATIO_MARGIN "<<total.margin<<"\n"
      <<"STATUS "<<(total.accepted==total.leaves?"PASS":"INCOMPLETE")<<"\n";
}
