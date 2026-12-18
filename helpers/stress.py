from helpers.groups import *

scale = {'V':1, 'CV':1, 'VC':2, 'CVC': 2, 'VV':3, 'CVV':3, 'VVC':4, 'CVVC':4} #theory confirmed, long voweled syllables are nasty

def characterize_reduced(syllable):
    #find the vowel
    vowel = syllable[0]
    for i in syllable:
        if i in V:
            vowel = i
            break
    #onset-coda split, doesnt which side(s) the nucleus falls on
    onset = syllable[:syllable.find(vowel)]
    coda = syllable[syllable.find(vowel):]
    #characterize each
    onset = characterize(onset)
    coda = characterize(coda)
    #consonant count each
    onset_count = sum(1 for i in onset if i == 'C')
    coda_count = sum(1 for i in coda if i == 'C')
    
    while 'CC' in onset or 'CC' in coda:
        onset = onset.replace('CC','C')
        coda = coda.replace('CC', 'C')

    #a single onset consonant (or none) adds no weight: V = CV, VC = CVC, VV = CVV, VVC = CVVC
    #extra onset consonants (clusters) still count
    extra_onset = max(onset_count - 1, 0)

    #(character, total_consonant, coda) per syllable
    return scale['C' + coda], extra_onset + coda_count, coda_count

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

def stress(word, passive = False): #dict{pos:syll}
    L, d = hyphenation(word, passive)
    shape = {key:characterize_reduced(value) for key, value in d.items()}
    seperated = list(word)
    if len(d)>1:
        ultimate = L[-1]
        penultimate = L[-2]
        #comapre character, if equal then consonant count, if equal then coda
        acute = "\u0301"
        
        #print(shape[penultimate], shape[ultimate])
        #print(d.values())
        
        if shape[ultimate][0] == shape[penultimate][0] and shape[ultimate][0] == 8:
            if shape[penultimate]<shape[ultimate]:
                seperated.insert(penultimate+1, acute)
            else:
                seperated.insert(ultimate+1, acute)
        else:
            if shape[penultimate]>shape[ultimate]:
                seperated.insert(penultimate+1, acute)
            elif shape[penultimate]==shape[ultimate]:
                if passive and penultimate == L[0]:
                    seperated.insert(ultimate+1, acute)
                else:
                    seperated.insert(penultimate+1, acute)
            else:
                seperated.insert(ultimate+1, acute)
    return ''.join(seperated)
print(stress('netjmaĝ', True))