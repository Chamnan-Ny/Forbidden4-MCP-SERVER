# RSA Chained (crypto, 312p, 21 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F39945DC46E847E`
> Repository: p4-team/ctf
> Original path: 2019-09-21-dragonctf/rsachained/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-09-21-dragonctf/rsachained/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2019 09 21 Dragonctf
**Difficulty:** 

## Description

The general idea for the solution is to use the private key equation for RSA: This obviously holds, because it's the basis for RSA decryption, and also we simply know that d == modinv(e,phi(N)) We can rewrite the above equation as: The value k is some integer, however we know that d < phi(N) (from definition, d is after all calculated mod phi(N)) and both d and e are positive integers and so is phi(N) so k can't be more than e. Since e = 1667 we can brute-force all possible values of k so following from here on we will assume k is a known constant, and in code we will simply loop over them. What we know in the task is d0 = d mod 21050. Now we change d for d0 getting: We end up with: This is

## Concept

The general idea for the solution is to use the private key equation for RSA: This obviously holds, because it's the basis for RSA decryption, and also we simply know that d == modinv(e,phi(N)) We can rewrite the above equation as: The value k is some integer, however we know that d < phi(N) (from definition, d is after all calculated mod phi(N)) and both d and e are positive integers and so is phi(N) so k can't be more than e. Since e = 1667 we can brute-force all possible values of k so following from here on we will assume k is a known constant, and in code we will simply loop over them. What we know in the task is d0 = d mod 21050. Now we change d for d0 getting: We end up with: This is

## Objective

Reproduce the documented solution for RSA Chained (crypto, 312p, 21 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- General math basis
- General math basis (command 2)
- General math basis (command 3)
- Case `N = p*q*r

## Tools

python, gmpy2, sage

## Phases

### analysis: General math basis

The general idea for the solution is to use the private key equation for RSA: This obviously holds, because it's the basis for RSA decryption, and also we simply know that d == modinv(e,phi(N)) We can rewrite the above equation as: The value k is some integer, however we know that d < phi(N) (from definition, d is after all calculated mod phi(N)) and both d and e are positive integers and so is phi(N) so k can't be more than e. Since e = 1667 we can brute-force all possible values of k so follow

Documented artifact:
e * d == 1 mod phi(N)

### analysis: General math basis (command 2)

The general idea for the solution is to use the private key equation for RSA: This obviously holds, because it's the basis for RSA decryption, and also we simply know that d == modinv(e,phi(N)) We can rewrite the above equation as: The value k is some integer, however we know that d < phi(N) (from definition, d is after all calculated mod phi(N)) and both d and e are positive integers and so is phi(N) so k can't be more than e. Since e = 1667 we can brute-force all possible values of k so follow

Documented artifact:
e * d - k*phi(N) = 1

### analysis: General math basis (command 3)

The general idea for the solution is to use the private key equation for RSA: This obviously holds, because it's the basis for RSA decryption, and also we simply know that d == modinv(e,phi(N)) We can rewrite the above equation as: The value k is some integer, however we know that d < phi(N) (from definition, d is after all calculated mod phi(N)) and both d and e are positive integers and so is phi(N) so k can't be more than e. Since e = 1667 we can brute-force all possible values of k so follow

Documented artifact:
e * d == 1 mod phi(N)
(e * d) mod 2**1050 == (1 mod phi(N)) mod 2**1050
(e mod 2**1050) * (d mod 2**1050) mod 2**1050 == (1 mod phi(N)) mod 2**1050
e * d0 == (1 mod phi(N)) mod 2**1050
e * d0 - k*phi(N) == 1 mod 2**1050

### analysis: Case `N = p*q*r`

First case we will tackle is N = p*q*r simply because it's the easiest one to spot. For the other two equations we actually don't know which one is which. In order to spot for this case, we simply need to calculate GCD of all public keys. Since there are 2 keys which share factor r their GCD will be r, while all others will be 1: This way get get to know that we're looking at keys 1 and 2 and r = 3261997255044888595299276363443024573491120134423485426339519607010578440655151036167142118573696200

```python
def main():
    n = [  859120656206379031921714646885063910105407651892527052187347867316222596884434658659405822448255608155810241715879240998190431705853390924506125009673776539735775578734295308956647438104082568455604755897347443474837969627723792555180605570061543466558710984713039896691188382997755705425087392982168984185229388761020298907843938651747237132404355197739247655148879984476412365078220648181358131779226613410257975180399575865809381114503102493767755197618305439592514756307937482535824886677028869214462143121897901687818277055753103973809215799348093165770108731899625440232334370794010877047571087634088643565878666814823597,
        1311485515090222718982495198730831073955174624382380405255882886012541076751694096664143914783345786808989030195914045177845164364400711539537456739170589346033729436625658871146633553503774866142568716068953663977222002088477902235884717082069070796901652820969777833174034685816622756524282480580399883160755030115364291412718061758142515305389808681261201028647918631486855998332674824264495109641835596608336454102370944531225289276734441189842117114187272485368222698210402692987316946307402124818683662256285425749745044473836534317911693431019535047343774304237969249813708212575639444584092633692220540287380100087406907,
        1575060449430659140207638391055943675863526369065063706350412723523667837574603957873052861827978497667790320751709825539894814309966419985565518167069012257059970719629265514554227032833047486506557616694792185308331642271153817395624694602567048186971822198162003259057599067679515651509006583655734337286195372119659961892695887527649792831639865587192165588971284597107150903552624259996427357055727777299373593229142742726141314990452184229476917038184267241036918602554417997784006066104066098902608890274713296413328177121301222893743767266080583504425094092518398681307182308611729107396812972850405735757668088697847951,
        4232819155839550922279592842719433946891627776859962079814516253452165389036653289438928378562503361802962808867376036446065199400114343981489770467719433842467863790025157645790790546711434342749173114584205175937908175583479179580810260063208858154629604787679080148158778144242635384249890271882097552355559004259916015878919322278402739861284711967004042252592561170311676956442870143264815298550428890342085615270647716168020441562257255689477157387477157201225997667848750302348483724394538068236632998615714647043723202692215390463632895984121932442861483996529680353143769212467480570412438553808228897441253339977829074399
    ]
    for c in itertools.combinations(n, 2):
        g = gcd(c[0], c[1])
        if g != 1:
            print(c[0], c[1])
            print(g)
```

**Expected:** shown in https://github.

### analysis: Case `N = p*q*r` (command 2)

First case we will tackle is N = p*q*r simply because it's the easiest one to spot. For the other two equations we actually don't know which one is which. In order to spot for this case, we simply need to calculate GCD of all public keys. Since there are 2 keys which share factor r their GCD will be r, while all others will be 1: This way get get to know that we're looking at keys 1 and 2 and r = 3261997255044888595299276363443024573491120134423485426339519607010578440655151036167142118573696200

Documented artifact:
e * d0 - k*phi(N) == 1 mod 2**1050

**Expected:** shown in https://github.

### analysis: Case `N = p*q*r` (command 3)

First case we will tackle is N = p*q*r simply because it's the easiest one to spot. For the other two equations we actually don't know which one is which. In order to spot for this case, we simply need to calculate GCD of all public keys. Since there are 2 keys which share factor r their GCD will be r, while all others will be 1: This way get get to know that we're looking at keys 1 and 2 and r = 3261997255044888595299276363443024573491120134423485426339519607010578440655151036167142118573696200

Documented artifact:
(p-1)*(q-1)*(r-1) = 
(p-1)*(qr-q-r+1) = 
pqr-pq-pr+p-qr+q+r-1 = 
N-pq-pr+p-qr+q+r-1 = | *r
Nr-pqr-pr^2+pr-qr^2+qr+r^2-r =
Nr-N-pr^2+pr-qr^2+qr+r^2-r = |*p
Nrp-Np-p^2r^2+p^2r-pqr^2+pqr+pr^2-rp = 
Nrp-Np-p^2r^2+p^2r-Nr+N+pr^2-pr

**Expected:** shown in https://github.

### analysis: Case `N = pq**2`

Now let's tackle another case using pretty much the same approach. The only different is the equation since now phi(N) = (p-1)*(q-1)*q and N = pq^2 Notice we multiply here by q and not by p, simply because q appears already in first and in second power, so getting rid of q would be much more difficult. And again we end up with equation depending on a single variable q, so we can plug this back in: And we can again proceed with identical sage code, with the exception for the equation part which i

Documented artifact:
(p-1)*(q-1)*q = 
(p-1)*(q^2-q) = 
pq^2-pq-q^2+q = 
N-pq-q^2+q = | *q
Nq-pq^2-q^3+q^2 = 
Nq-N-q^3+q^2

### analysis: Case `N = pq**2` (command 2)

Now let's tackle another case using pretty much the same approach. The only different is the equation since now phi(N) = (p-1)*(q-1)*q and N = pq^2 Notice we multiply here by q and not by p, simply because q appears already in first and in second power, so getting rid of q would be much more difficult. And again we end up with equation depending on a single variable q, so we can plug this back in: And we can again proceed with identical sage code, with the exception for the equation part which i

Documented artifact:
e*d0*q - k*(Nq-N-q^3+q^2) == q mod 2**1050

### analysis: Case `N = pq**2` (command 3)

Now let's tackle another case using pretty much the same approach. The only different is the equation since now phi(N) = (p-1)*(q-1)*q and N = pq^2 Notice we multiply here by q and not by p, simply because q appears already in first and in second power, so getting rid of q would be much more difficult. And again we end up with equation depending on a single variable q, so we can plug this back in: And we can again proceed with identical sage code, with the exception for the equation part which i

```python
results = solve_mod([e*d0*X - k*(n*X-n-X*X*X + X*X) == X], 2^1050)
```

### analysis: Case `N=p*q` where `q.nbits() == 1400`

Now we need to tacle the last equation, proceeding the same way as before. In this case more classically phi(N) = (p-1)*(q-1): And as before we arrive at equation with a single unknown p. We plug it back in: And we can solve it with the same sage code with equation being: And from this we recover the last p:

Documented artifact:
(p-1)*(q-1) = 
pq-p-q+1 = 
N-p-q+1 = |*p
Np-p^2-pq+p =
Np-p^2-N+p

### analysis: Case `N=p*q` where `q.nbits() == 1400` (command 2)

Now we need to tacle the last equation, proceeding the same way as before. In this case more classically phi(N) = (p-1)*(q-1): And as before we arrive at equation with a single unknown p. We plug it back in: And we can solve it with the same sage code with equation being: And from this we recover the last p:

Documented artifact:
e*d0*p - k*(Np-p^2-N+p) == p mod 2**1050

### analysis: Case `N=p*q` where `q.nbits() == 1400` (command 3)

Now we need to tacle the last equation, proceeding the same way as before. In this case more classically phi(N) = (p-1)*(q-1): And as before we arrive at equation with a single unknown p. We plug it back in: And we can solve it with the same sage code with equation being: And from this we recover the last p:

```python
results = solve_mod([e*d0*X - k*(n*X-X*X-n+X) == X], 2^1050)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-09-21-dragonctf/rsachained/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-09-21-dragonctf/rsachained/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
