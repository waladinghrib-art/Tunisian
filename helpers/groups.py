V = ['a','e','i','o','u']

C = ['b', 'c', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p', 'q', 'r', 's', 't', 'v', 'w', 'x', 'y', 'z', 'đ', 'ğ', 'ĝ', 'ġ', 'ħ', 'ꝁ', 'ş', 'ŧ', 'ḍ', 'ṣ', 'ṭ', 'ẓ']

PERSONS = ["eene","enti","húe","híe","aħne","entoume","houme"]

RAA = [
    ['riit','riit','raa','raat','riine','riito','raaw'],
    ['nra','tra','yra','tra','nraaw','traaw','yraaw'],
    ['ꝁanra', 'ra', 'ꝁalyra', 'ꝁaltra', 'ꝁanraaw', 'raaw', 'ꝁalyraaw']
    ]

JEE = [
    ['jiit','jiit','jee','jeet','jiine','jiito','jeew'],
    ['nji','tji','yji','tji','njiiw','tjiiw','yjiiw'],
    ['ꝁanji', 'iije', 'ꝁalyji', 'ꝁaltji', 'ꝁanjiiw', 'iijeew', 'ꝁalyjiiw']
    ]

BEE = [
    ['biit','biit','bee','beet','biine','biito','beew'],
    ['neebe','teebe','yeebe','teebe','neebeo','teebeo','yeebeo'],
    ['ꝁanneebe', 'eebe', 'ꝁalyeebe', 'ꝁalteebe', 'ꝁanneebeew', 'eebeew', 'ꝁalyeebeew']
    ]

KLEE = [
    ['kliit','kliit','klee','kleet','kliine','kliito','kleew'],
    ['neekel','teekel','yeekel','teekel','neeklo','teeklo','yeeklo'],
    ['ꝁanneekel', 'koul', 'ꝁalyeekel', 'ꝁalteekel', 'ꝁanneeklo', 'koulo', 'ꝁalyeeklo']
    ]

ꝀĐEE = [
    ['ꝁđiit','ꝁđiit','ꝁđee','ꝁđeet','ꝁđiine','ꝁđiito','ꝁđeew'],
    ['neeꝁeđ','teeꝁeđ','yeeꝁeđ','teeꝁeđ','neeꝁđo','teeꝁđo','yeeꝁđo'],
    ['ꝁanneeꝁeđ', 'ꝁouđ', 'ꝁalyeeꝁeđ', 'ꝁalteeꝁeđ', 'ꝁanneeꝁđo', 'ꝁouđo', 'ꝁalyeeꝁđo']
    ]

WQOF = [
    ['wqoft','wqoft','wqof','woqfet','wqofne','wqofto','woqfo'],
    ['neeqef','teeqef','yeeqef','teeqef','neeqfo','teeqfo','yeeqfo'],
    ['ꝁanneeqef', 'eeqef', 'ꝁalyeeqef', 'ꝁalteeqef', 'ꝁanneeqfo', 'eeqfo', 'ꝁalyeeqfo']
    ]

f = {"klee":KLEE,"ꝁđee":ꝀĐEE,"raa":RAA,"jee":JEE, "wqof":WQOF, "bee":BEE}

fp = {'raa':'traa', 'jee':'tjee'}

fc = {'raa':'warra','jee':'jayye','klee':'wakkel','ꝁđee':'waꝁꝁeđ','wqof':'waqqef'}

g = {"oa":('o','aa'),"oi":('o','ii'),'ee':('e','ee'),'ou':('o','ou'),'ei':('e','ii')}

gc = {"oa":'w',"oi":'y','ee':'y','ou':'w','ei':'y'}

irregulars = ["klee","ꝁđee","raa","bee","jee","wqof"]

characterize = lambda verb : (''.join(['C' if i in C else ('V' if i in V else i) for i in verb])) if verb else ''
 
def group(verb, override = False): #str -> str

    #naughty empty input
    if not verb: return ''

    verb = verb.lower()

    #irregular verbs
    if verb in irregulars: return characterize(verb)

    #passive and estimative verb classifications

    #loop takes place when there is no override, when a verb starts with t or st
    #and is NEITHER passive or estimative, there is override and loop never takes place
    if not override:
        if verb[:3] == "sta":
            if len(verb[3:]) == 3: return "ECCVV"
            elif group(verb[3:], True): return 'E' + group(verb[3:], True)
        elif verb[:2] == "st" and group(verb[2:], True):
            return 'E' + group(verb[2:], True)
        elif verb[:2] == "te" and group(verb[2:], True):
            return 'P' + group(verb[2:], True)
        elif verb[0] == 't' and group(verb[1:]):
            return 'P' + group(verb[1:], True)
    #regular 1 to 7 groups + CtCVV
    c = characterize(verb)
    if len(verb) == 4 or c == "CCCVV":
        if c == "VCCV":
            return "V1"
        return c #CCCVV included
    elif len(verb)>4: #CV, CVC,VVC
        if c[-2:] == 'CV':
            return 'V1'
        elif c[-3:] == 'CVC':
            return 'V2'
        elif c[-3:] == 'VVC': return 'V3'
        else: return ''
    else: return ''

