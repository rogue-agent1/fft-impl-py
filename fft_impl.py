import cmath,math
def fft(x):
    n=len(x)
    if n<=1: return x
    even=fft(x[0::2]);odd=fft(x[1::2])
    T=[cmath.exp(-2j*cmath.pi*k/n)*odd[k] for k in range(n//2)]
    return[even[k]+T[k] for k in range(n//2)]+[even[k]-T[k] for k in range(n//2)]
def ifft(x):
    n=len(x);r=fft([v.conjugate() for v in x]);return[v.conjugate()/n for v in r]
def demo():
    signal=[math.sin(2*math.pi*k/16)+0.5*math.sin(2*math.pi*3*k/16) for k in range(16)]
    F=fft([complex(x) for x in signal])
    mags=[abs(f) for f in F[:len(F)//2+1]]
    peak=max(range(len(mags)),key=lambda i:mags[i])
    print(f"FFT of 16-pt signal: peak at bin {peak}, mag={mags[peak]:.2f}")
    rec=ifft(F);err=max(abs(signal[i]-rec[i].real) for i in range(len(signal)))
    print(f"Reconstruction error: {err:.2e}")
if __name__=="__main__": demo()
