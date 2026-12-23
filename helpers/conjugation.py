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

def generate(verb, weak, override):
    if verb in f:
        match verb:
            case "raa":
                return "rii", "raa", "raa", "ra", "rii", "raa", verb
            case "jee":
                return "jii", "jee", "jii", "ji", "jii", "jee", verb
            case "bee":
                return "bii", "bee", "eebee", "eebe", "bii", "bee", verb
            case "klee":
                return "klii", "klee", "eekl", "eekel", "klii", "klee", verb
            case "ꝁđee":
                return "ꝁđii", "ꝁđee", "eeꝁđ", "eeꝁeđ", "ꝁđii", "ꝁđee", verb
            case "wqof":
                return verb, "woqf", "eeqf", "eeqef", verb, "woqfe", verb
                
    gr = group(verb, override)
    if not gr or not valid(characterize(verb)): raise VerbFormError("Verb failed to be classified by module \"groups\"")
    p = q = r = s = t = u = v = verb
    e = 'e' if verb[0] in C and verb[1] in C else ''
    if gr[0] in {'E', 'P'}:
        p, q, r, s, t, u, v = ep_generate(verb, weak)
    
    elif len(gr) == 4 or gr == "CCCVV":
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
                u = a + c + b + d + 'e' #metathesis
                q = a + c + b + d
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
            case _: raise VerbFormError(f"{v} follows an unknown group <{gr}>")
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
                u = verb + 'e'
                q = verb
                r = s = e + verb
            case _: raise VerbFormError(f"{v} follows an unknown group <{gr}>")

    return p, q, r, s, t, u, v

def ep_generate(verb, weak):
    # non-past : r, s
    # past : t, u, p, q
    if verb[:3] == "sta":
        if len(verb[3:]) == 3:
            verb+=verb[-1]
        prefix = "sta"; verb = verb[3:]
    elif verb[:2] == "st":
        prefix = "st"; verb = verb[2:]
    elif verb[:2] == "te":
        prefix = "te"; verb = verb[2:]
    elif verb[0] == 't':
        prefix = "t"; verb = verb[1:]
    else: return (None for _ in range(7))
    #if verb in fp: return fp[verb]
    # teqraa -> netqra; traa -> netra; stfeed -> nestfeed; stagref -> nestagref; glee -> stagle -> nestagle
    # tekteb -> netkteb/
    p, q, _, _, t, u, v = list(generate(verb, weak, True))
    
    def csp(part): #consonant-stacking principle
        #CVCC... -> CCC... /
        return part[:2]+part[3:]
    
    match prefix:
        case "te" | 't': #automatically implies stem verb is CC-initial resp. CV-initial (maybe V-initial i'll investigate)
            s = "et" + verb # qraa, kteb, staad, hatt, qaal, gadde, facter
            r = "et" + q
        case "st":
            s = "est" + verb # hatt, qaal, gadde, facter
            r = "est" + q
        case _:
            s = "esta" + p #dgaa -> sta dga, hmel -> sta hmel
            r = "esta" + csp(p)
            u = csp(p) + 'e'
            q = csp(p)
        
    
    def pre(x):
        if prefix[-1] in V:
            if x[0] in C and x[1] in V:
                result = prefix[:-1] + x
            else:
                result = prefix + x
        else:
            result = prefix + x
        return result

    
    p = pre(p)
    q = pre(q)
    # klee -> etteekel
    if group(verb) == "CCVV":
        if verb in f:
            r = f'ettee{verb[0]}{verb[1]}'
            s = f'ettee{verb[0]}e{verb[1]}'
        else: s = s[:-1]; v = v[:-1]
    t = pre(t)
    u = pre(u)
    v = pre(v)

    return p, q, r, s, t, u, v

def refined(word, v):
    #diphthong collapse
    checks = False
    for glide in range(1,len(word)):
        if word[glide-1] in {'e', 'o'} and word[glide] in {'w', 'y'}:
            if glide>1:
                if word[glide-2]!= word[glide-1]:
                    checks = True
            else:
                checks = True
            if checks:
                word = word.replace(f'{word[glide-1]}w', 'ou').replace(f'{word[glide-1]}y', 'ii')
    
    if word[-1] == 'o' and word[-2] in V:
            word = word[:-1] + 'w' #compative vowel + w and consonant + o
    
    #color theory
    laryngeals = {'ħ', 'ĝ'} #front phone
    emph_uvulars = {'q', 'ꝁ', 'ḍ', 'ṣ', 'ṭ'} #central phone
    try:
        if (word[-1] in laryngeals or word[-1] in emph_uvulars) and word[-2]=='e':
            if word[-3]!='e': word = word[:-2]+'a'+word[-1]
    except: pass
    
        
    def fill(v):
        d = {}
        i = 0
        j = 0
        while i<len(v):
            if i!=len(v)-1 and v[i]=='c':
                d[j] = (v[i+1], i)
                j+=1
            i+=1
        return d
    
    d = fill(v)
    d_aux = fill(word)

    L = list(word)
    for j in range(min(len(d), len(d_aux))):
        if d[j][0] in {'e', 'i'} and d_aux[j][0] not in {'e', 'i'}:
            L[d_aux[j][1]] = 's'
        elif d[j][0] not in {'e', 'i'} and d_aux[j][0] in {'e', 'i'}:
            L[d_aux[j][1]] = 'k'    

    return ''.join(L)

number_componsate = {'2':'ġ','3':'ĝ', '4':'đ', '5': 'ꝁ', '6': 'ŧ', '7':'ħ', '8':'ğ', '9':'ş'}

def numbers_to_letters(text):
    temp = ''
    i = 0
    while i < len(text):
        if text[i] == '.' and i + 1 < len(text):
            match text[i+1]:
                case 't': temp += 'ṭ'
                case 's': temp += 'ṣ'
                case 'd': temp += 'ḍ'
                case 'z': temp += 'ẓ'
                case _: temp+=text[i:i+2]
            i += 2
        elif text[i] == '\\' and i + 1 < len(text):
            match text[i+1]:
                case 't': temp += 'ŧ'
                case 'd': temp += 'đ'
                case 's': temp += 'ş'
                case 'h': temp += 'ħ'
                case 'k': temp += 'ꝁ'
                case 'g': temp += 'ğ'
                case _: temp += text[i:i+2]
            i += 2
        else:
            temp += text[i]
            i += 1
    return ''.join(number_componsate[ch] if ch in number_componsate else ch for ch in temp)


# --------- Main Functions -----------

def conjugate(verb, weak = '', override = False): # str -> list
    if verb in f: return f[verb]

    p, q, r, s, t, u, v = generate(verb, weak, override)
    #imperative completion diagram
    ep = 'n' if s[0] in V else ''
    return [[refined(i.format(p = p, q = q, r = r, s = s, t = t, u = u, v = v, ep = ep), v) for i in j] for j in Common]

def causative(verb, weak = '', override = False): # str -> str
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
    if verb[0] in V: return "tt" + verb
    e = 'e' if verb[1] in C else ''
    return 't' + e  + verb

def estimative(verb, override = False):
    gr = group(verb, override)
    a = 'a' if verb[0] in C and verb[1] in C else ''
    return 'st' + a  + verb[:-1] if gr == "CCVV" else 'st' + a  + verb