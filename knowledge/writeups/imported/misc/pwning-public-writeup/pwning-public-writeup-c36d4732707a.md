# misc350 more

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-058FEA8E725C357E`
> Repository: pwning/public-writeup
> Original path: hitcon2016/misc350-more/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/misc350-more/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

We're asked to connect to a remote service which challenges us to solve a series of challenges with regex. This is similar to RegExpert, but the challenges are even harder.

## Concept

We're asked to connect to a remote service which challenges us to solve a series of challenges with regex. This is similar to RegExpert, but the challenges are even harder.

## Objective

Reproduce the documented solution for misc350 more and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag

## Tools

python, strings

## Phases

### flag_recovery: Flag

After solving these four challenges, you get the following message: Congratz! You are now our CRO (Chief Regular Officer). ATTENTION! HUGE GIFT IS COMING! 3...2...1... ^([[dKSbqJWjnuhQ}iyfspkUPY <REDACTED_FLAG>BPoIrXFW ]&&[^Oo zE}PvdBl\-:DkcUXifjnLMueryg]&&[^EmlpD}TYbiaNonudjHAwzCUcQkxf{vSWFrXgIOBV]&&[f:VLxUeGFYMEoaWyPchBbvA]&&[^XsZjFxQ:wAgqiE{er\-fODTd]&&[^EtZlYUze\-G{JgyVcfknDSXCRo:jx]])([[srkgOMniDpXEujfdVwBYUKJmWAQ{Sqh\-oRa b]&&[IVyWRAJBxiGkDoefLQt]&&[^Y:PsuMK br{mjZkgG]&&

```text
s = [None]
out = ''
def add(x):
    global s, out
    x = x.pop()
    s.append(x)
    out += x
def backref(x):
    global s, out
    out += s[x]
def mkset(x):
    x = x.replace("\-", "-")
    if x[0] == '^':
        return set(map(chr, xrange(0, 256))) - set(x)
    else:
        return set(x)

add(mkset("dKSbqJWjnuhQ}iyfspkUPY HBFxtRE{GCLOXwoNcv") & mkset("^dqEpDvkz\-}BPoIrXFW ") & mkset("^Oo zE}PvdBl\-:DkcUXifjnLMueryg") & mkset("^EmlpD}TYbiaNonudjHAwzCUcQkxf{vSWFrXgIOBV") & mkset("f:VLxUeGFYMEoaWyPchBbvA") & mkset("^XsZjFxQ:wAgqiE{er\-fODTd") & mkset("^EtZlYUze\-G{JgyVcfknDSXCRo:jx"))
add(mkset("srkgOMniDpXEujfdVwBYUKJmWAQ{Sqh\-oRa b") & mkset("IVyWRAJBxiGkDoefLQt") & mkset("^Y:PsuMK br{mjZkgG") & mkset("^KVcqnRYdojLQXsrBlzeyDI gbStGZ") & mkset(" ZEMnjAbkH{iQKmzgDtTsFpxXI:uCvfUVdqSlBwYP") & mkset("^qsbGCEn:NFDhyU{") & mkset("^}\-zWEAOTJSMrIaPHChvN{Y") & mkset("tvYkLJrTiAxeVnHmjQ I{FpRqESyzONlKCWg\-cX"))
add(mkset("^Ssk}\-mqKUOARXIuZLgDpHeM") & mkset("OFxcVeqJHbtYvmuza") & mkset("jKHYwgPpsntbkCdl\-UxBTZFaVGzSOrvem") & mkset("^gKyqRLDMcA kWmlHEJGPXSdxeZ\-F:sobz}rC") & mkset("pRwAFqeKc{jnzU ClmNOhiYWPxytVbufX:GTg") & mkset("^zmUMVNk}SWCiDGLFTP:Xsea\-") & mkset("\-QVjC:woRJtFAvkIbEKGYi{DLaxf") & mkset("PVcx wFZNuklmqbzshpedGf}tWSaTXo\-OiL"))
add(mkset("^xNFB:TzpysbwA ") & mkset("^wyNXgCKLTMIbAtRU") & mkset("^eGIdM SroOjLpDVNatWA\-JKqCwU") & mkset("xUEnXRGLmCHkdTMuBZeSqc}yh:IpwlQA") & mkset("TC\-<REDACTED_FLAG>cS") & mkset("BFVabZicAu sEqmLxdTP"))
add(mkset("td\-{kaP iEFWqCZlOomnSVeG}") & mkset("mAzYtkBZjEH oWligRncIhNs}") & mkset("vYeb\-VAg:oQSRwjMkd") & mkset("IPgS}kr DiazyxudVHneNsEcmoQRBtbMGKhWq") & mkset("QNkdSTWKF vBoqPXJrItayA") & mkset("<REDACTED_FLAG>unxpYBmVq vwoSOdUIbCjtH"))
add(mkset("^Xm fQlHLDeGJtwqgCTxAB") & mkset("^Odhsi{lPbyotmRFkzHcAf XEIuGVKYaeUWJwgjZpM") & mkset("^FgG}sPyXEdTwWxvcrCUjN:\-M") & mkset("^abJd\-IFyWeEixGM{V:ATrOqLposcvNU ") & mkset("ukRGnoW VBK}yq"))
add(mkset("nzK{aRQwqYIsZvuMxyO:GUFWb\-lrSc") & mkset("DULOQ{IxBgRAhymMJe") & mkset("^tuEybwanKZhJOVlUQ\-ioRM XfvqP:NrdcIDzAxeH"))
add(mkset("PujVDm:<REDACTED_FLAG>HSaUlXdMBZLYio") & mkset("^MiWlhQtrfDodTHGS") & mkset("RzwgjWbda}SDUcXHfBAos{mI\-lQOtYJ") & mkset("^vZQBsXYo{VxjCpFyD") & mkset("\-emjNSv:LPkVta}IoTzdYGKCDq{fQnJhRybUZAOF") & mkset("iHPGNJkaScdY:BtIRVmXOw}M") & mkset("Z RkohALFygUut}NYdmGQprEeIWwxqs") & mkset("nDUCkRQLlqTPHstyhxoA\-Guap"))
add(mkset("^T\-DkmjSx{zGO CLB:FZEiIVKUfqH") & mkset("JbR qf:ey{jQOrVBM") & mkset("BHQcfZr:iyovVLPJRptgM}FGX{neSulwT") & mkset("^Pag}fD:vu LHdRoYshziXTQFmpZCtlwG") & mkset("vL <REDACTED_FLAG>PqBTpAuhFCGKJsO") & mkset("^SpOVGYWwKZHsravMnIkDci:uogPjAXxBCUfbqRQEy") & mkset("^VIEGU:<REDACTED_FLAG>lmzM"))
add(mkset("YOepxMTni{sFR UdlkhtJrKo:ZDHXEzASgGVf") & mkset("<REDACTED_FLAG>KQoItyYSbaR:OGE") & mkset("^EpAWqdDONwLTtCkm ZMsy") & mkset("^kpd\-nASNDaLvWhmMyEeYJoHjGOTziX{IF l") & mkset("^bse{rtKxY\-kyOd") & mkset("^QKMdVsRvaq}AyCHneglrXDTcSo{UIbZFNOj") & mkset("ivfpnNSbIROhCj\-MDuwygazmqxoPL:KGAc") & mkset("GnCOM}DsfxoBSUzHItXFQiPEpVbdkq:hRcTJLeg") & mkset("^hDtfnY\-KZgRLSFz"))
add(mkset("JYOmFnZCMyLoQGNXz}kUgDdW A{wscevhbIRqSE") & mkset("^aJdQXmlVHroTfw") & mkset("^vzeKuJiFGST\-cDm jVqCdNy:") & mkset("^kDLtoJsfixvMXpVE SBRd\-AU:lQuqP}cYn") & mkset("^jeAMXfFpBlYO dWgShJRqv}TUNCbkzP") & mkset("qwGYZmefjtJNbL:gyuiKPsMn}BprTDIkRFocvx") & mkset("^tMI:U}uzkK\-Ogad"))
backref(9)
add(mkset("^tAjm\-<REDACTED_FLAG>:nXoCkxFu") & mkset("<REDACTED_FLAG>u") & mkset("gJx u:YONUlbM{CKrocsk") & mkset("gJHCARb\-Z WnfTGzjp:MhYaFseVwSrli") & mkset("^}GUxR{yKl\-AfMXiFOYNHkw") & mkset("^xAUOIVozPv\-gQJsjLSe") & mkset("^U}QipGex{quvHDZ JA") & mkset("^YRFsayHbzjQ:CL\-tDxlpN"))
backref(5)
add(mkset("S\-kYJaogmdW{cVK}AFCsnf Irqile:X") & mkset("<REDACTED_FLAG>\-RWvdy") & mkset("u\-PnYjdrtB colfQHOIDKSbZUiJ{") & mkset("^E}uHVzplmiIvaFCZksy:AnWMeo") & mkset("^gmu}\-eJXlTqIZL") & mkset("zKVJgdFDEvcLksjYBHmGRWTiPlwMOSXC :bt}Z") & mkset("URKEWj\-qx{ekAglQ:DozcaMtHsB hPFCYZu") & mkset("^ARlmN}TuUZ{fFhsX:iJ") & mkset("^LVdTwsPjaRQGpJYcXeMHuxEBZ{q\-kKlFWmtg"))
add(mkset("^TeW{vc}rJCqVgyHOPZpwM") & mkset("^xnevtzrilpJXHISOTdGCumAwqEsU") & mkset("hTFAEIaNMuyXHe:QiSr\-fLm}vbYUD{RkJBgKq x") & mkset("XCLNRxtPivVnhBKu\-olwpYsEWzkUMqaeGT{") & mkset("kCVXKEPwQWDh{qYmBOgZUlIaRHN:jJv\-bTxMncs ") & mkset("^dQqWLhNBmjCtoOYyGTSMFzVRli}rvHgkA ") & mkset("^{dUaK}t:gLFlfVEeTvmCNIxqZYijnJokspWcAHbSX"))
add(mkset("^wEaDvpNlILVQAXGu") & mkset("^rDnApNtPmeVUuLoJQ}FRBKwqy O") & mkset("^\-eE:YlaJk}yRoLWugzdVZPT MDvrqHUGn") & mkset("^n}zejcgb{Gsfk\-J NaiolwEYWDHdLTM:VmyXAvpQq") & mkset("nckSa}mzWJU:BxPwltY{TVMsvXpoGeiOI") & mkset("akS\-Iy}mvL{lWU:GNDHQKYATCsErdgpzOM wX"))
backref(3)
add(mkset("^}KWdlCNqGHBjJhsDIMrAEp") & mkset("^mFnOYG iXrjVdT") & mkset("^E B\-AzxKQX{SyvJb:gIRqkdUhtNG") & mkset("u{noSO}Kg\-WDYp:javyV") & mkset("^eHBZVpkxUFCw:f") & mkset(" WPRGxOuBimLkYc:wsadqf}lyJzvDUnNAQKbVIj\-e") & mkset("JNwKD{aUoie qEyWrpPkZBFTh"))
backref(12
```

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/misc350-more/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/misc350-more/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
