from helpers.groups import *

Common=[['{t}t','{t}t','{v}','{u}t','{p}ne','{p}to','{q}o'],['n{s}','t{s}','y{s}','t{s}','n{r}o','t{r}o','y{r}o'],['ꝁan{ep}{s}','{s}','ꝁaly{s}','ꝁalt{s}','ꝁan{ep}{r}o','{r}o','ꝁaly{r}o']]

class VerbFormError(Exception): pass

def valid(char):
    test = True
    i = 0
    while test and i<len(char):
        test = char[i] in {'C', 'V'}
        i+=1
    return test

def generate(verb, weak, override = False):
    if verb in f: return f[verb]
    gr = group(verb, override)

    if not gr or not valid(characterize(verb)): raise VerbFormError("Verb failed to be classified by module \"groups\"")

    p = q = r = s = t = u = v = verb
    e = 'e' if verb[0] in C and verb[1] in C else ''
    if gr[0] in {'E', 'P'}: 
        (p, q, r, s, t, u, v) = ep_generate(verb, weak)
    
    elif len(verb) == 4 or gr == "CCCVV":
        if gr == "CCCVV":
            a, k, b, c, d = verb
            a+=k
        else: a,b,c,d = verb
        match gr:
            case "CVCC":
                t = p = verb + "ii"
                u = verb + 'e'
                q = verb
                r = s = a + weak + c + d
            case "CCVC":
                if c!='a': weak = c
                t = p  = verb
                u = q = a + c + b + d + 'e' #metathesis
                r = weak + a + b + d
                s = weak + a + b + 'e' + d
            case "CCVV" | "CCCVV":
                x = 'a' if weak == 'a' else 'e'
                t = p = a + b + "ii"
                u = q = verb
                r = x + a + b + weak*2
                s = x + a + b + weak
            case "CVVC":
                wp, wnp = g[weak]
                u = verb + 'e'
                q = verb
                t = p = a + wp + d
                r = s = a + wnp + d
            case _: raise VerbFormError("Unkown")
    else:
        match gr:
            case "V1":
                *a, b = verb
                a = ''.join(a)
                t = p = a + "ii"
                u = q = a + b*2
                r = e + a + "ii"
                s = e + a + 'i'
            case "V2":
                *a, b, c = verb
                a = ''.join(a)
                t = p = verb
                u = a + c + 'e'
                q = a + c
                r = e + a + c
                s = e + verb
            case "V3":
                *a, b, c, d = verb
                a = ''.join(a)
                t = p = a + c + d
                u = q = verb
                r = s = e + verb
            case _: raise VerbFormError("Unknown verb")

    return p, q, r, s, t, u, v

def ep_generate(verb, weak):
    # non-past : r, s
    # past : t, u, p, q
    e = 'e' if verb[0] in C and verb[1] in C else ''
    if verb[0:3] == "sta":
        prefix = "sta"; verb = verb[3:]
    elif verb[0:2] == "st":
        prefix = "st"; verb = verb[2:]
    elif verb[0:2] == "te":
        prefix = "te"; verb = verb[2:]
    elif verb[0] == 't':
        prefix = "t"; verb = verb[1:]
    else: return (None for _ in range(7))
    if verb in fp: return fp[verb]
    #teqra -> netqra; tra -> netra; stfeed -> nestfeed; stagref -> nestagref; glee -> stagle -> nestagle
    match prefix:
        case "te" | 'e':
            s = r = "et" + verb
        case "sta":
            s = r = prefix + verb
        case _:
            s = r = verb
    ch = characterize(verb[-3:])
    match ch:
        case "CCV":
            r += r[-1]
        case "CVC":
            r = r[:-2] + r[-1] # CVC -> CC: gmal -> gml
    p, q, _, _, t, u, v = list(generate(verb, weak))
    p = prefix + p
    q = prefix + q
    r = prefix + r
    s = prefix + s
    t = prefix + t
    u = prefix + u
    v = prefix + v

    e = 'e' if r[0] in C and r[1] in C else ''
    r = e + r
    e = 'e' if s[0] in C and s[1] in C else ''
    s = e + s

    return p, q, r, s, t, u, v

def o_to_w (word):
    word = word.replace('ew','ou').replace('ow','ou').replace('ey','ii') #dipthong collapse
    if word[-1] == 'o' and word[-2] in V:
        word = word[:-1] + 'w'
    return word

# --------- Main Functions -----------

def conjugate(verb, weak, override = False): # str -> list
    if verb in f: return f[verb]
    p, q, r, s, t, u, v = generate(verb, weak, override)
    #imperative completion diagram
    ep = 'n' if s[0] in V else ''
    return [[o_to_w(i.format(p = p, q = q, r = r, s = s, t = t, u = u, v = v, ep = ep)) for i in j] for j in Common]

def causative(verb, weak, override = False): # str -> str
    if verb in irregulars:
        if verb in fc: return fc[verb]
        else: raise VerbFormError("This irregular verb does not have a causative form")
    gr = group(verb, override)
    if len(verb) == 4: 
        a, b, c, d = verb
        match gr:
            case "CVCC" | "CCVC":
                if b in C:
                    return f"{a}a{b*2}e{d}"
                else:
                    return f"{a}a{c*2}e{d}"
            case "CCVV":
                return f"{a}a{b*2}{c}"
            case _:
                return f"{a}a{gc[weak]*2}e{d}"

    else: raise VerbFormError("V1, V2, V3 and CtCVV are not assigned causative forms")

def passive(verb):
    e = 'e' if verb[0] in C and verb[1] in C else ''
    return 't' + e  + verb

def estimative(verb, override = False):
    gr = group(verb, override)
    a = 'a' if verb[0] in C and verb[1] in C else ''
    return 'st' + a  + verb[:-1] if gr == "CCVV" else 'st' + a  + verb

#print(conjugate("tensee", 'e')) #fiha mochkla
#print(generate(passive("msee"), 'i'))