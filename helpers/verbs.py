try: from helpers.conjugation import*
except: from conjugation import *

def get(L, number, person, gender = 'n', aspect = 0):
    if person>1: person = 2
    x = person + number - 2
    if gender.lower()[0] == 'f': x = 3
    if person == 2: x += 3
    return L[aspect][x]

class verb:
    def __init__(self, verb, weak = None, override = False):
        self.verb = verb
        self.weak = weak
        self.override = override
        self.L = conjugate(self.verb, self.weak, self.override)
        self.group = group(verb, override)
    def __getitem__(self, args):
        #Person → Number → Gender → Tense/Aspect/Mood → Voice
        #verb[person, number, gender, aspect, mood, voice]
        #----------------------------------
        #person: 1, 2, 3
        #number: 1 or >1
        #gender: m, f
        #aspect: np, p, imp
        #------------------------------------
        # person, number, gender, aspect, voice = args
        L = self.L
        l = len(args)
        match l:
            case 1:
                raise Exception("gang, you gotta enter more than one parameter to get anything")
            case 2:
                person, number = args
                return get(L, person, number)

            case 3:
                #just person, number and gender
                person, number, gender = args
                return get(L, person, number, gender)
            case 4:
                person, number, gender, aspect = args
                if isinstance(aspect, str):
                    aspect = aspect.lower()
                    match aspect[0]:
                        case 'p':
                            aspect = 0
                        case 'n':
                            aspect = 1
                        case _:
                            aspect = 2
                return get(L, person, number, gender, aspect)
            case 5:
                person, number, gender, aspect, voice = args
                voice = voice.lower()
                if voice[0] == 'x':
                    L = conjugate(passive(causative(self.verb, self.weak, self.override)), self.weak, self.override)
                elif voice[0] == 'p':
                    L = conjugate(passive(self.verb), self.weak, self.override)
                elif voice[0] == 'c':
                    L = conjugate(causative(self.verb, self.weak, self.override), self.weak, self.override)
                if isinstance(aspect, str):
                    aspect = aspect.lower()
                    match aspect[0]:
                        case 'p':
                            aspect = 0
                        case 'n':
                            aspect = 1
                        case _:
                            aspect = 2
                return get(L, person, number, gender, aspect)
            case _:
                raise Exception("gang, max parameters are 5")
    def __repr__(self):
        return str(conjugate(self.verb, self.weak, self.override))

#Person → Number → Gender → Tense/Aspect/Mood → Voice
#verb[person, number, gender, aspect, mood, voice]
#----------------------------------
#person: 1, 2, 3
#number: 1 or >1
#gender: m, f
#aspect: np, p, imp
#voice: a, p, c, x
#------------------------------------
# person, number, gender, aspect, voice = args

<<<<<<< HEAD
print(verb('raa'))
=======
if __name__ == "__main__":
    print(verb('tekteb'))
>>>>>>> refs/remotes/origin/main
