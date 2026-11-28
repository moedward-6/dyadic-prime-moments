"""Fixed-conductor two-window computation. Run with Python 3 and NumPy."""
import math
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss


def bump(x):
    value = np.zeros_like(x)
    inside = (1 < x) & (x < 2)
    value[inside] = np.exp(4 - 1 / ((x[inside] - 1) * (2 - x[inside])))
    return value


def small_primes(stop):
    flags = np.ones(stop + 1, dtype=bool)
    flags[:2] = False
    for p in range(2, math.isqrt(stop) + 1):
        if flags[p]:
            flags[p*p::p] = False
    return np.flatnonzero(flags)


def prime_power_batches(y, stop, primes):
    first = (math.floor(y) + 1) | 1
    for lo in range(first, stop + 1, 2**21):
        hi = min(stop + 1, lo + 2**21)
        flags = np.ones((hi - lo + 1)//2, dtype=bool)
        for pp in primes[1:]:
            p = int(pp)
            if p*p >= hi:
                break
            start = max(p*p, ((lo+p-1)//p)*p)
            if start % 2 == 0:
                start += p
            flags[(start-lo)//2::p] = False
        n = lo + 2*np.flatnonzero(flags)
        yield n, np.log(n)
    ns, logs = [], []
    for pp in primes[1:]:
        p = int(pp)
        n = p*p
        while n <= stop:
            if n > y:
                ns.append(n)
                logs.append(math.log(p))
            n *= p
    yield np.asarray(ns, dtype=np.int64), np.asarray(logs)


nodes, weights = leggauss(128)
xx = 1.5 + nodes/2
xxw = weights*bump(xx)**2/2
basis = np.array([np.ones_like(xx), xx-1.5, (xx-1.5)**2])
gram = (basis*xxw) @ basis.T
chol = np.linalg.cholesky(gram)
normalizer = np.linalg.inv(chol)


def measure(q, y, check=False):
    stop = int(2*y)
    rows = np.zeros((q, 3))
    diagonal = 0.
    direct = np.zeros(stop+1) if check else None
    for n, logp in prime_power_batches(y, stop, small_primes(math.isqrt(stop))):
        x = n/y
        z = logp*bump(x)/math.sqrt(y)
        diagonal += np.dot(z,z)
        if check:
            direct[n] = z
        residues = n % q
        for j in range(3):
            rows[:, j] += np.bincount(residues, weights=z*(x-1.5)**j, minlength=q)
    h = q//2
    v = rows[:h] - rows[h:]
    # For 0<r<h, the representative of -r is (h-r)+h.
    A = v.T @ v
    H = -v[1:].T @ v[:0:-1] + np.outer(v[0], v[0])
    if check:
        diag = np.dot(direct, direct)
        da = diag
        dh = 0.
        for g in range(h, 2*stop+1, h):
            sign = (-1)**(g//h)
            if g<=stop:
                da += 2*sign*np.dot(direct[g:], direct[:-g])
            lo, hi = max(0,g-stop), min(stop,g)
            dh += sign*np.dot(direct[lo:hi+1], direct[g-hi:g-lo+1][::-1])
        if abs(da-A[0,0])+abs(dh-H[0,0]) >= 1e-10:
            raise ArithmeticError("Direct and residue-class shift sums disagree.")
    return A,H,diagonal


# The omitted tail changes the twin-prime product by relative O(1/10**6).
odd = small_primes(10**6)[1:]
c2 = np.prod(1.0 - 1.0/(odd-1.0)**2)


def model(q, y, order):
    abscissae, quad = leggauss(order)
    nshift = int(8*y/q)
    coeff = np.full(nshift+1,2*c2)
    for p in small_primes(nshift)[1:]:
        coeff[p::p] *= (p-1)/(p-2)
    diff, refl = 0., 0.
    for t in range(1,nshift+1):
        v = t*q/(2*y)
        for kind,lo,hi in [(0,1.,2.-v),(1,max(1.,v-2),min(2.,v-1))]:
            if lo>=hi:
                continue
            x = (hi+lo)/2 + (hi-lo)/2*abscissae
            z = x+v if kind==0 else v-x
            term = (-1)**t*coeff[t]*(hi-lo)/2*np.dot(quad,bump(x)*bump(z))
            if kind==0:
                diff += 2*term
            else:
                refl += term
    return np.array([diff,refl])


def run(k):
    q = 2**k
    L = math.log(q)
    a1,h1,d1 = measure(q,q*L,k==10)
    a2,h2,d2 = measure(q,q*L**2,k==10)
    da,dh = a2-a1,h2-h1
    dm = da-dh
    norm = normalizer @ dm @ normalizer.T
    eig = np.linalg.eigvalsh((norm+norm.T)/2)
    mods = [model(q,q*L**2,o)-model(q,q*L,o) for o in (64,128)]
    if max(abs(mods[0]-mods[1])) >= 2e-8:
        raise ArithmeticError("Model quadrature failed the consistency check.")
    mod_a, mod_h = mods[1] + [d2-d1,0.]
    return (da[0,0],dh[0,0],dm[0,0],mod_a,mod_h,dm[0,0]-(mod_a-mod_h),*eig)


if __name__ == '__main__':
    print("k delta_A delta_H delta_V model_delta_A model_delta_H real_minus_model eig_min eig_mid eig_max", flush=True)
    for k in (map(int,sys.argv[1:]) if sys.argv[1:] else range(10,25)):
        print(k, *(f'{v:+.8f}' for v in run(k)), flush=True)
