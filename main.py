from groups import group

Common=[['{t}t','{t}t','{v}','{u}t','{p}ne','{p}to','{q}o'],['n{s}','t{s}','y{s}','t{s}','n{r}o','t{r}o','y{r}o'],['{s}','{r}o']]

print(group("sthee"))

def generate(verb, weak): return []

class verb:
    def __init__(self, verb, weak):
        L = generate(verb, weak)
        L=[[i.replace('ew','ou').replace('ow','ou').replace('ey','ii') for i in j] for j in L]
        self.verb = verb
        self.group = group(verb)
        self.tense = None
        self.person = None
        self.number = None
        self.mood = "Indicative"
        self.voice = "Active"

    def conjugate(self, tense, person, number, mood, voice):
        self.tense = tense
        self.person = person
        self.number = number
        self.mood = "Indicative" if mood is None else mood
        self.voice = "Active" if voice is None else voice
        # Implement conjugation logic here based on the provided parameters

    def __str__(self):
        return f"{self.verb} (Tense: {self.tense}, Person: {self.person}, Number: {self.number}, Mood: {self.mood}, Voice: {self.voice})"