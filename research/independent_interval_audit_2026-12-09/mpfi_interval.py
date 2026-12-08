import ctypes as C
LIB=C.CDLL('/usr/lib/x86_64-linux-gnu/libmpfi.so.0')
MPFRLIB=C.CDLL('/usr/lib/x86_64-linux-gnu/libmpfr.so.6')
class _MPFR(C.Structure):
    _fields_=[('_mpfr_prec',C.c_long),('_mpfr_sign',C.c_int),('_mpfr_exp',C.c_long),('_mpfr_d',C.POINTER(C.c_ulong))]
class _MPFI(C.Structure):
    _fields_=[('left',_MPFR),('right',_MPFR)]
P=C.POINTER(_MPFI); FP=C.POINTER(_MPFR)
for fn,args in {
 'mpfi_init2':[P,C.c_long],'mpfi_clear':[P], 'mpfi_set':[P,P],
 'mpfi_set_str':[P,C.c_char_p,C.c_int], 'mpfi_add':[P,P,P], 'mpfi_sub':[P,P,P],
 'mpfi_mul':[P,P,P], 'mpfi_div':[P,P,P], 'mpfi_neg':[P,P], 'mpfi_abs':[P,P],
 'mpfi_sqrt':[P,P], 'mpfi_exp':[P,P], 'mpfi_log':[P,P], 'mpfi_sin':[P,P],
 'mpfi_cos':[P,P], 'mpfi_atan2':[P,P,P], 'mpfi_const_pi':[P],
 'mpfi_get_left':[FP,P], 'mpfi_get_right':[FP,P]
}.items():
 f=getattr(LIB,fn); f.argtypes=args; f.restype=C.c_int if fn=='mpfi_set_str' else C.c_int
MPFRLIB.mpfr_init2.argtypes=[FP,C.c_long]
MPFRLIB.mpfr_clear.argtypes=[FP]
MPFRLIB.mpfr_get_str.argtypes=[C.c_void_p,C.POINTER(C.c_long),C.c_int,C.c_size_t,FP,C.c_int]
MPFRLIB.mpfr_get_str.restype=C.c_void_p
MPFRLIB.mpfr_free_str.argtypes=[C.c_void_p]
MPFRLIB.mpfr_cmp_si.argtypes=[FP,C.c_long]; MPFRLIB.mpfr_cmp_si.restype=C.c_int
MPFRLIB.mpfr_cmp_d.argtypes=[FP,C.c_double]; MPFRLIB.mpfr_cmp_d.restype=C.c_int
MPFRLIB.mpfr_get_d.argtypes=[FP,C.c_int]; MPFRLIB.mpfr_get_d.restype=C.c_double
PREC=256
class I:
    __slots__=('v',)
    def __init__(self,x=0):
        self.v=_MPFI(); LIB.mpfi_init2(C.byref(self.v),PREC)
        if isinstance(x,I): LIB.mpfi_set(C.byref(self.v),C.byref(x.v))
        elif isinstance(x,str):
            s=x if x.startswith('[') else x
            rc=LIB.mpfi_set_str(C.byref(self.v),s.encode(),10)
            if rc: raise ValueError((x,rc))
        elif isinstance(x,int):
            rc=LIB.mpfi_set_str(C.byref(self.v),str(x).encode(),10)
            if rc: raise ValueError((x,rc))
        elif isinstance(x,float):
            rc=LIB.mpfi_set_str(C.byref(self.v),repr(x).encode(),10)
            if rc: raise ValueError((x,rc))
        elif isinstance(x,(list,tuple)) and len(x)==2:
            rc=LIB.mpfi_set_str(C.byref(self.v),('['+str(x[0])+','+str(x[1])+']').encode(),10)
            if rc: raise ValueError((x,rc))
        else: raise TypeError(type(x))
    def __del__(self):
        try: LIB.mpfi_clear(C.byref(self.v))
        except Exception: pass
    def _bin(self,fn,o):
        if 'Cplx' in globals() and isinstance(o,Cplx): return getattr(o, {'mpfi_add':'__radd__','mpfi_sub':'__rsub__','mpfi_mul':'__rmul__','mpfi_div':'__rtruediv__'}[fn])(self)
        o=o if isinstance(o,I) else I(o); z=I()
        getattr(LIB,fn)(C.byref(z.v),C.byref(self.v),C.byref(o.v)); return z
    def __add__(self,o): return self._bin('mpfi_add',o)
    __radd__=__add__
    def __sub__(self,o): return self._bin('mpfi_sub',o)
    def __rsub__(self,o): return I(o)._bin('mpfi_sub',self)
    def __mul__(self,o): return self._bin('mpfi_mul',o)
    __rmul__=__mul__
    def __truediv__(self,o): return self._bin('mpfi_div',o)
    def __rtruediv__(self,o): return I(o)._bin('mpfi_div',self)
    def __neg__(self):
        z=I(); LIB.mpfi_neg(C.byref(z.v),C.byref(self.v)); return z
    def __abs__(self):
        z=I(); LIB.mpfi_abs(C.byref(z.v),C.byref(self.v)); return z
    def __pow__(self,n):
        if not isinstance(n,int): raise TypeError('integer power only')
        if n<0: return I(1)/(self**(-n))
        z=I(1); b=self; k=n
        while k:
            if k&1: z=z*b
            b=b*b; k//=2
        return z
    def endpoint(self,which):
        x=_MPFR(); MPFRLIB.mpfr_init2(C.byref(x),PREC)
        getattr(LIB,'mpfi_get_'+which)(C.byref(x),C.byref(self.v))
        exp=C.c_long(); p=MPFRLIB.mpfr_get_str(None,C.byref(exp),10,75,C.byref(x),0)
        s=C.string_at(p).decode(); MPFRLIB.mpfr_free_str(p); MPFRLIB.mpfr_clear(C.byref(x))
        return s,exp.value
    @property
    def lo(self): return self.endpoint('left')
    @property
    def hi(self): return self.endpoint('right')
    def lower_cmp(self,n):
        x=_MPFR(); MPFRLIB.mpfr_init2(C.byref(x),PREC); LIB.mpfi_get_left(C.byref(x),C.byref(self.v)); r=MPFRLIB.mpfr_cmp_si(C.byref(x),int(n)); MPFRLIB.mpfr_clear(C.byref(x)); return r
    def upper_cmp(self,n):
        x=_MPFR(); MPFRLIB.mpfr_init2(C.byref(x),PREC); LIB.mpfi_get_right(C.byref(x),C.byref(self.v)); r=MPFRLIB.mpfr_cmp_si(C.byref(x),int(n)); MPFRLIB.mpfr_clear(C.byref(x)); return r
    def upper_lt(self,o):
        o=o if isinstance(o,I) else I(o)
        a=_MPFR(); b=_MPFR(); MPFRLIB.mpfr_init2(C.byref(a),PREC); MPFRLIB.mpfr_init2(C.byref(b),PREC)
        LIB.mpfi_get_right(C.byref(a),C.byref(self.v)); LIB.mpfi_get_right(C.byref(b),C.byref(o.v))
        r=MPFRLIB.mpfr_cmp(C.byref(a),C.byref(b))<0
        MPFRLIB.mpfr_clear(C.byref(a)); MPFRLIB.mpfr_clear(C.byref(b)); return r
    def upper_gt(self,o): return (o if isinstance(o,I) else I(o)).upper_lt(self)
    def lower_gt(self,o):
        o=o if isinstance(o,I) else I(o)
        a=_MPFR(); b=_MPFR(); MPFRLIB.mpfr_init2(C.byref(a),PREC); MPFRLIB.mpfr_init2(C.byref(b),PREC)
        LIB.mpfi_get_left(C.byref(a),C.byref(self.v)); LIB.mpfi_get_left(C.byref(b),C.byref(o.v))
        r=MPFRLIB.mpfr_cmp(C.byref(a),C.byref(b))>0
        MPFRLIB.mpfr_clear(C.byref(a)); MPFRLIB.mpfr_clear(C.byref(b)); return r
    def lower_d(self):
        x=_MPFR(); MPFRLIB.mpfr_init2(C.byref(x),PREC); LIB.mpfi_get_left(C.byref(x),C.byref(self.v)); r=MPFRLIB.mpfr_get_d(C.byref(x),3); MPFRLIB.mpfr_clear(C.byref(x)); return r
    def upper_d(self):
        x=_MPFR(); MPFRLIB.mpfr_init2(C.byref(x),PREC); LIB.mpfi_get_right(C.byref(x),C.byref(self.v)); r=MPFRLIB.mpfr_get_d(C.byref(x),2); MPFRLIB.mpfr_clear(C.byref(x)); return r
    def __lt__(self,o):
        o=o if isinstance(o,I) else I(o); return self.upper_d()<o.lower_d()
    def __gt__(self,o):
        o=o if isinstance(o,I) else I(o); return self.lower_d()>o.upper_d()
    def __le__(self,o): return self<o or self==o
    def __ge__(self,o): return self>o or self==o
    def __eq__(self,o):
        try: o=o if isinstance(o,I) else I(o); return self.lower_d()==self.upper_d()==o.lower_d()==o.upper_d()
        except Exception:return False
    def __repr__(self): return f'[{self.lo},{self.hi}]'
def unary(fn,x):
    x=x if isinstance(x,I) else I(x); z=I(); getattr(LIB,fn)(C.byref(z.v),C.byref(x.v)); return z
def sqrt(x): return unary('mpfi_sqrt',x)
def exp(x): return unary('mpfi_exp',x)
def log(x): return unary('mpfi_log',x)
def sin(x): return unary('mpfi_sin',x)
def cos(x): return unary('mpfi_cos',x)
def atan2(y,x):
    y=y if isinstance(y,I) else I(y); x=x if isinstance(x,I) else I(x); z=I(); LIB.mpfi_atan2(C.byref(z.v),C.byref(y.v),C.byref(x.v)); return z
pi=I(); LIB.mpfi_const_pi(C.byref(pi.v))
class Cplx:
    __slots__=('real','imag')
    def __init__(self,re=0,im=0): self.real=re if isinstance(re,I) else I(re); self.imag=im if isinstance(im,I) else I(im)
    def __add__(self,o):
        o=o if isinstance(o,Cplx) else Cplx(o); return Cplx(self.real+o.real,self.imag+o.imag)
    __radd__=__add__
    def __sub__(self,o):
        o=o if isinstance(o,Cplx) else Cplx(o); return Cplx(self.real-o.real,self.imag-o.imag)
    def __rsub__(self,o): return Cplx(o)-self
    def __neg__(self): return Cplx(-self.real,-self.imag)
    def __mul__(self,o):
        o=o if isinstance(o,Cplx) else Cplx(o); return Cplx(self.real*o.real-self.imag*o.imag,self.real*o.imag+self.imag*o.real)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=o if isinstance(o,Cplx) else Cplx(o); den=o.real*o.real+o.imag*o.imag
        return Cplx((self.real*o.real+self.imag*o.imag)/den,(self.imag*o.real-self.real*o.imag)/den)
    def __rtruediv__(self,o): return Cplx(o)/self
    def __pow__(self,n):
        if not isinstance(n,int): raise TypeError
        if n<0:return Cplx(1)/(self**(-n))
        z=Cplx(1);b=self;k=n
        while k:
            if k&1:z=z*b
            b=b*b;k//=2
        return z
    def __abs__(self): return sqrt(self.real*self.real+self.imag*self.imag)
    def __repr__(self): return f'({self.real})+i({self.imag})'
def cexp(z):
    z=z if isinstance(z,Cplx) else Cplx(z)
    e=exp(z.real); return Cplx(e*cos(z.imag),e*sin(z.imag))
def mpc(re=0,im=0): return Cplx(re,im)
def sym(x): return I('['+str(-abs(x).upper_d())+','+str(abs(x).upper_d())+']')