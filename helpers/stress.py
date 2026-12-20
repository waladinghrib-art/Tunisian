from helpers.groups import *

def characterize_reduced(syllable):
    #find the vowel
    vowel = syllable[0]
    for i in syllable:
        if i in V:
            vowel = i
            break
    #onset-coda split, doesnt which side(s) the nucleus falls on
    onset_letters = syllable[:syllable.find(vowel)]
    coda_letters = syllable[syllable.find(vowel):]
    #characterize each
    onset = characterize(onset_letters)
    coda = characterize(coda_letters)
    #consonant count each
    onset_count = sum(1 for i in onset if i == 'C')
    coda_count = sum(1 for i in coda if i == 'C')

    long_vowel = coda.startswith('VV')
    if (long_vowel and coda_count >= 1) or coda_count >= 2:
        weight = 'superheavy'
    elif long_vowel or coda_count == 1:
        weight = 'heavy'
    else:
        weight = 'light'

    k = 0
    while k < len(coda_letters) and coda_letters[k] in V:
        k += 1
    lone_t = onset_letters == 't' or (len(onset_letters) <= 1 and coda_letters[k:] == 't')

    return weight, lone_t

#efhem -> EF-hem
#etfhem -> etf-HEM
#esthee -> esthee

#tbayyett -> tbay-yett
#tbay-yet

#VCV -> V-CV
#VCCV -> VC-CV
#VCCCV -> if C1==C2 VCC-CV else VC-CCV
#VCCCCV -> VCC-CCV

#VVCV -> VV-CV
#VVCCV -> VVC-CV

#edde -> ed-de
#eeşkoun -> eeş-koun

#o+2c, o==c then c>o?
# bay-yett - bay-yet - tbay-yet

def hyphenation(word, passive): #str -> dict{pos:syll}
    aux = [i for i in range(len(word)) if word[i] in V] #position of every single vowel
    L = []
    i = 0
    while i<len(aux):
        L.append(aux[i])
        if aux[i]+1 in aux:
            i+=1 #if double-vowel, record only the first one
        i+=1
    
    d = {} #d = {pos : syll}
    
    slide = 0
    for i in range(len(L)-1): #now that's one position
        match L[i+1]-L[i]:
                case 2 | 3:
                    d[L[i]] = word[slide:L[i+1]-1]
                    slide = L[i+1]-1
                case 5:
                    d[L[i]] = word[slide:L[i+1]-2]
                    slide = L[i+1]-2
                case 4:
                    if not passive:
                        d[L[i]] = word[slide:L[i+1]-1]
                        slide = L[i+1]-1
                    else:
                        d[L[i]] = word[slide:L[i+1]-2]
                        slide = L[i+1]-2
                case 1:
                    pass
                case _:
                    raise ValueError
    d[L[-1]] = word[slide:]
    return L, d #[pos], {pos:syll}

def stress(word, passive = False, hortative = False): #dict{pos:syll}
    if passive ==  1: hortative = True
    L, d = hyphenation(word, passive)
    shape = {key:characterize_reduced(value) for key, value in d.items()}
    seperated = list(word)
    if len(d)>1:
        ultimate = L[-1]
        penultimate = L[-2]
        acute = "\u0301"
        
        #print(shape[penultimate], shape[ultimate])
        #print(d.values())
        
        if shape[ultimate][0] == 'superheavy':
            stressed = ultimate
        elif passive and penultimate == L[1 if hortative else 0] and shape[penultimate][1]:
            stressed = ultimate
        else:
            stressed = penultimate
        seperated.insert(stressed+1, acute)
    return ''.join(seperated)