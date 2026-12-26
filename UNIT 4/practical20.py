# Practical 20: Bayesian network joint probability
# Variables: Burglary (B), Earthquake (E), Alarm (A)
P_B, P_E = 0.001, 0.002
P_A_BE = 0.95
P_A_B_notE = 0.94
P_A_notB_E = 0.29
P_A_notB_notE = 0.001
def joint(b, e, a):
    pb = P_B if b else 1-P_B
    pe = P_E if e else 1-P_E
    pa = {(1,1):P_A_BE, (1,0):P_A_B_notE,
          (0,1):P_A_notB_E, (0,0):P_A_notB_notE}[(b,e)]
    return pb * pe * (pa if a else 1-pa)
print("P(B=true,E=true,A=true) =", joint(1,1,1))
print("P(A=true) =", sum(joint(b,e,1) for b in (0,1) for e in (0,1)))
