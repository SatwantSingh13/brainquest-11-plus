"""Original authored language content and deterministic language question families."""
import string, random
# name | setting | challenge | action | outcome | motive
STORIES="""Amira|the school garden|the seedlings were wilting|moved the pots into the shade|the leaves stood upright again|protect the young plants
Ben|the village library|the return box was jammed|asked the librarian for help|the books could be returned safely|avoid damaging the books
Chloe|the riverside path|a duckling was separated from its family|watched quietly from a distance|the duckling rejoined its mother|avoid frightening the birds
Dev|the science classroom|his bridge model kept collapsing|added triangular supports|the bridge held a heavier load|make the structure stronger
Eliza|the community hall|the concert programmes were mixed up|sorted them by performance order|each visitor received the right programme|help the audience follow the concert
Farah|the allotment|birds were eating the strawberries|placed a net above the plants|more berries survived until picking time|protect the fruit
George|the school playground|a new pupil was standing alone|invited the pupil to join a game|the pupil made two new friends|make someone feel welcome
Hana|the museum|the map was difficult to understand|matched the symbols to the key|she found the dinosaur gallery|find the correct room
Isaac|the kitchen|the cake mixture looked too dry|checked the recipe and added milk|the baked cake was soft|follow the recipe accurately
Jaya|the railway station|a train had been delayed|read the departure board again|she found the next service|plan the journey
Kai|the sports centre|a football was losing air|used a pump to inflate it|the team could continue practising|make the ball usable
Lila|the beach|plastic litter had gathered near the rocks|collected it with a litter picker|the area became cleaner|protect the shore
Maya|the art room|her paint colours looked muddy|rinsed the brush between colours|the painting became brighter|keep the colours distinct
Noah|the school pond|the water level had fallen|reported the change to a teacher|the teacher arranged a safe inspection|help the pond wildlife
Olivia|the music room|the violin sounded out of tune|used a tuner with her teacher|the notes sounded clear|improve the sound
Parth|the cycling track|a helmet strap was loose|adjusted the strap before riding|the helmet fitted securely|ride safely
Quinn|the bookshop|two books had similar covers|compared the titles and authors|the correct book was chosen|avoid buying the wrong book
Rosa|the park|a path was blocked by fallen branches|followed the signed alternative route|she reached the picnic site safely|avoid the obstacle
Sam|the school canteen|the food waste bin was nearly full|told a member of staff|the bin was emptied before lunch ended|keep the canteen tidy
Tara|the village square|a stall's paper signs were blowing away|secured them with clips|the prices stayed visible|help shoppers read the prices
Uma|the drama studio|the actors kept missing their entrances|made a simple cue sheet|the rehearsal ran more smoothly|help everyone enter on time
Victor|the nature reserve|a bird was too far away to identify|looked through binoculars|he recognised its striped wings|observe without disturbing wildlife
Willow|the craft workshop|paper kept tearing at the fold|pressed a ruler along the crease|the paper folded neatly|produce a clean fold
Xavier|the classroom|the clock had stopped|replaced its battery with permission|the clock began working again|keep track of lesson time
Yasmin|the garden shed|the seed packets had no clear labels|wrote the plant names on envelopes|the seeds were easier to find|organise the planting supplies
Zane|the swimming pool|he was unsure which lane to use|asked the lifeguard|he joined the correct lesson group|follow the pool rules
Aditi|the computer room|a document contained unfinished edits|saved a separate draft copy|the original remained unchanged|preserve the earlier work
Blake|the orchard|apples were bruising in a deep basket|placed them in shallow trays|fewer apples were damaged|handle the fruit gently
Cara|the theatre|a costume button had come loose|asked the costume helper to sew it back|the costume was ready before the show|prepare for the performance
Dylan|the school office|a parcel had no recipient name|checked the delivery note|the parcel reached the intended teacher|deliver it correctly
Esme|the bakery|the bread dough had not risen|waited in a warmer spot as advised|the dough grew larger|give the yeast time to work
Finn|the camping field|the tent pegs were coming loose|pushed them firmly into the ground|the tent stayed stable|secure the shelter
Grace|the observatory|clouds hid the Moon|watched a recorded lunar observation|she still learned about lunar craters|continue learning despite the weather
Harriet|the market|she had only a small shopping budget|compared prices before choosing|she bought everything on her list|stay within the budget
Idris|the school greenhouse|the thermometer showed rising heat|asked an adult to open a vent|the temperature fell|prevent overheating
Jess|the tennis court|the chalk boundary was fading|helped redraw the line|players could judge the boundary|make the game fair
Kiran|the local history centre|an old photograph had no date|compared it with dated photographs|he narrowed down its likely year|understand the photograph's history
Leah|the assembly hall|the microphone was too quiet|tested the sound with a technician|the speech could be heard at the back|make the speaker audible
Milo|the model railway club|a carriage kept leaving the track|checked that its wheels were straight|the train ran smoothly|fix the mechanical problem
Nina|the school corridor|the noticeboard was crowded|grouped notices by subject|pupils found announcements more easily|make information easier to locate
Omar|the climbing centre|he could not reach the next hold|asked the instructor for a different route|he completed a suitable climb|practise at a manageable level
Pia|the garden centre|two plants looked almost identical|read their care labels|she selected the shade-loving plant|choose a suitable plant
Ravi|the village fete|the raffle tickets were out of order|arranged them by number|the draw was easier to check|keep the draw organised
Sofia|the school studio|a clay bowl had uneven sides|smoothed the clay with a damp sponge|the bowl became more even|improve the shape
Theo|the football pitch|a puddle covered part of the playing area|alerted the coach|the team moved to a dry area|avoid slipping
Una|the reading corner|the light was too dim|asked to move nearer the window|she could read comfortably|see the text clearly
Vikram|the recycling centre|he was unsure where cardboard belonged|read the signs above the containers|the cardboard went into the correct container|sort waste properly
Wren|the aquarium|the glass was misted near a display|viewed the fish from another window|she could see the fish clearly|observe the animals
Yusuf|the community garden|the watering cans were empty|refilled them at the tap|other volunteers could water their plots|help the other gardeners
Zoe|the school exhibition|a model's description was missing|wrote a short explanatory label|visitors understood what the model showed|explain the display"""
# adjective | synonym | antonym
LEX="""brave|courageous|cowardly
calm|peaceful|agitated
ancient|old|modern
rapid|swift|slow
bright|luminous|dim
generous|giving|stingy
fragile|delicate|sturdy
gloomy|dismal|cheerful
honest|truthful|dishonest
polite|courteous|rude
silent|quiet|noisy
scarce|rare|abundant
tidy|neat|messy
weary|tired|energetic
tiny|minute|huge
clever|intelligent|foolish
eager|keen|reluctant
gentle|mild|harsh
fierce|ferocious|tame
smooth|even|rough
vacant|empty|occupied
damp|moist|dry
dull|boring|exciting
happy|joyful|miserable
strange|unusual|ordinary
simple|easy|complicated
difficult|challenging|straightforward
firm|solid|soft
wide|broad|narrow
deep|profound|shallow
remote|distant|nearby
fresh|new|stale
brief|short|lengthy
timid|shy|bold
loyal|faithful|disloyal
famous|renowned|unknown
grateful|thankful|ungrateful
patient|tolerant|impatient
careful|cautious|careless
accurate|precise|inaccurate
curious|inquisitive|indifferent
useful|helpful|useless
costly|expensive|cheap
lively|animated|listless
strong|powerful|weak
certain|sure|doubtful
vast|enormous|little
solemn|serious|playful
pleasant|agreeable|unpleasant
swift|speedy|sluggish"""
WORDS="""accommodate achievement address amateur ancient apparent appreciate argument attendance beautiful believe biscuit boundary brilliant calendar careful category ceiling cemetery century certain chocolate colleague colour committee comparison complete conscience conscious consequence continue convenient courage curious definite describe develop dictionary difference difficult disappear disappoint discipline discover disease distance education eighth embarrassed environment equipment excellent existence experience explanation familiar February foreign forty friend grammar guarantee guidance happiness height history imagine immediate important independent information interest interrupt knowledge language library lightning literature machine medicine mischievous necessary neighbour occasion opinion ordinary particular parliament peaceful peculiar permission physical possible possession practise precious preferred preparation privilege pronunciation puzzle question receive recognise recommend reference regular remember restaurant rhythm science separate shoulder signature similar sincerely soldier special strength successful surprise temperature thorough tomorrow tongue traffic trouble vegetable village Wednesday weight wonderful writing yesterday""".split()
NOUNS="""fox rabbit badger teacher baker sailor pilot artist cyclist doctor nurse painter farmer gardener singer dancer swimmer runner reader writer pupil child builder driver coach actor musician plumber cousin brother sister parent neighbour visitor guest librarian keeper ranger scientist engineer captain chef waiter porter student inventor explorer helper volunteer potter""".split()
VERBS=[('walk','walked'),('jump','jumped'),('paint','painted'),('play','played'),('wash','washed'),('clean','cleaned'),('open','opened'),('close','closed'),('count','counted'),('help','helped'),('cook','cooked'),('look','looked'),('watch','watched'),('listen','listened'),('arrive','arrived'),('travel','travelled'),('carry','carried'),('tidy','tidied'),('study','studied'),('try','tried'),('cry','cried'),('hurry','hurried'),('copy','copied'),('stop','stopped'),('drop','dropped'),('plan','planned'),('skip','skipped'),('hop','hopped'),('clap','clapped'),('shop','shopped'),('bake','baked'),('smile','smiled'),('dance','danced'),('move','moved'),('share','shared'),('change','changed'),('finish','finished'),('start','started'),('wait','waited'),('turn','turned'),('visit','visited'),('collect','collected'),('repair','repaired'),('measure','measured'),('search','searched'),('pack','packed'),('fold','folded'),('brush','brushed'),('sort','sorted'),('check','checked')]
def make_english(add,family,R,tier,P):
    rows=[l.split('|') for l in STORIES.splitlines()]
    assert len(rows)==50
    for i,(name,place,problem,action,outcome,motive) in enumerate(rows):
        pid=f'PASS-{i+1:03d}'
        passage=f'{name} was visiting {place} when {problem}. Rather than ignore the problem, {name} {action}. After this, {outcome}. '
        P.append(dict(id=pid,title=f'{name} at {place}',text=passage,source_type='original',review_status='pending',word_count=len(passage.split())))
        stems=['Who is the main person in the passage?','Where does the event take place?','What problem is described?','What action is taken to solve the problem?','What happens after the action?','What was most likely the reason for taking this action?']
        vals=rows[i]
        for j in range(6):
            distractors=list(dict.fromkeys(row[j] for row in rows if row[j]!=vals[j]))
            opts=[vals[j]]+R.sample(distractors,4)
            add('ENG','Reading comprehension',['Character','Setting','Retrieval','Action','Outcome','Inference'][j],['easy','easy','medium','medium','medium','hard'][j],stems[j],vals[j],opts,('The action and outcome suggest that ' if j==5 else 'The passage explicitly states that ')+['the main person is ','the setting is ','the problem is that ','the action taken was: ','the result is that ','the most likely purpose is to '][j]+vals[j]+'.',45,passage=pid)
    for i,line in enumerate(LEX.splitlines()):
        w,s,a=line.split('|')
        # neutral unrelated distractors, distinct from target
        others=['striped','wooden','circular','musical','portable','annual','metallic','edible','triangular','seasonal']
        # curated semantic alternatives still human-review pending
        ds=R.sample(others,3)
        add('ENG','Vocabulary','Synonyms',tier(i),f'Which word is closest in meaning to "{w}"?',s,[s,a]+ds,f'"{s}" means nearly the same as "{w}". "{a}" is an opposite.',30)
        ds=R.sample(others,3)
        add('ENG','Vocabulary','Antonyms',tier(i),f'Which word is the opposite of "{w}"?',a,[a,s]+ds,f'"{a}" expresses the opposite meaning of "{w}".',30)
    # 100 spelling questions: one correct standard spelling plus four plausible local edits.
    for i,w in enumerate(WORDS[:100]):
        bad=[]
        for j in range(len(w)-1):
            candidates=[w[:j]+w[j+1:],w[:j]+w[j+1]+w[j]+w[j+2:],w[:j]+w[j]*2+w[j+1:]]
            for x in candidates:
                if x!=w and x not in bad and x not in WORDS:bad.append(x)
        chosen=R.sample(bad,4)
        # include options in question fingerprint via stem target clue, avoiding revealing spelling
        add('ENG','Spelling','Word recognition',tier(i),'Select the correctly spelt word.',w,[w]+chosen,f'The standard spelling is "{w}". Compare its letter order with the alternatives.',30)
    for i,n in enumerate(NOUNS):
        add('ENG','Grammar','Subject-verb agreement',tier(i),f'Choose the present-tense word that completes: "The {n} ___ ready."', 'is',['is','are','am','be','were'],f'The singular subject "the {n}" takes "is" in the present tense.',30)
        add('ENG','Punctuation','Singular possession',tier(i),f'Which phrase correctly means the bag belonging to one {n}?',f"the {n}’s bag",[f"the {n}’s bag",f"the {n}s’ bag",f"the {n}s bag",f"the {n} bag’s",f"the {n}’s bag’s"],f'For one owner, use an apostrophe followed by s: {n}’s.',35)
        v,past=VERBS[i]
        add('ENG','Grammar','Past tense',tier(i),f'Choose the simple past tense of "{v}".',past,[past,v,v+'ing',v+'s',past+'s'],f'The simple past of "{v}" is "{past}".',30)
        add('ENG','Punctuation','Question marks',tier(i),f'Which ending correctly punctuates this direct question: "Where is the {n}"?', '?',['?','.','!',',',':'],'A direct question ends with a question mark.',25)
        add('ENG','Grammar','Articles',tier(i),f'Complete the phrase referring to any one {n}, not a specific one: "I saw ___ {n}."', 'an' if n[0] in 'aeiou' else 'a',['a','an','the','some','many'],f'Use {"an" if n[0] in "aeiou" else "a"} before the {"vowel" if n[0] in "aeiou" else "consonant"} sound at the start of "{n}".',30)
def make_verbal(add,family,R,tier):
    alphabet=string.ascii_uppercase
    def shift(s,n):return ''.join(alphabet[(alphabet.index(c)+n)%26] for c in s)
    words=list(dict.fromkeys(w.upper() for w in WORDS if 5<=len(w)<=11))
    def variants(s):
        output=[]
        for j in range(len(s)):
            v=s[:j]+shift(s[j],1)+s[j+1:]
            if v not in output:output.append(v)
        return output
    categories=[
        ['violin','trumpet','flute','harp','cello','clarinet','oboe'],
        ['carrot','parsnip','turnip','radish','beetroot','potato','swede'],
        ['oak','ash','birch','maple','willow','elm','beech'],
        ['sparrow','robin','eagle','falcon','owl','pigeon','heron'],
        ['ruby','emerald','sapphire','opal','amethyst','topaz','diamond'],
        ['shirt','trousers','jacket','skirt','coat','blouse','jumper'],
        ['hammer','saw','spanner','chisel','pliers','screwdriver','drill'],
        ['Mercury','Venus','Earth','Mars','Jupiter','Saturn','Neptune'],
        ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],
        ['football','tennis','rugby','cricket','hockey','badminton','basketball'],
        ['salmon','trout','cod','haddock','tuna','herring','mackerel'],
        ['bus','train','tram','bicycle','car','lorry','scooter']]
    groupnames=['musical instruments','root vegetables','trees','birds','gemstones','clothing','tools','planets','days of the week','sports','fish','vehicles']
    relations=[
        ('animal and young',[('cat','kitten'),('dog','puppy'),('horse','foal'),('cow','calf'),('sheep','lamb'),('goat','kid'),('duck','duckling'),('hen','chick')]),
        ('object and material',[('window','glass'),('newspaper','paper'),('typical rubber band','rubber'),('woolly scarf','wool'),('steel nail','steel'),('wooden chair','wood'),('cotton shirt','cotton')]),
        ('worker and usual workplace',[('teacher','school'),('librarian','library'),('baker','bakery'),('doctor','hospital'),('mechanic','garage'),('lifeguard','pool'),('farmer','farm')]),
        ('tool and its usual task',[('scissors','cutting'),('ruler','measuring'),('broom','sweeping'),('pen','writing'),('brush','painting'),('spade','digging'),('peeler','peeling')]),
        ('opposites',[('hot','cold'),('high','low'),('wet','dry'),('early','late'),('open','closed'),('full','empty'),('wide','narrow'),('smooth','rough')]),
    ]
    def gen(k,i):
        d=tier(i); word=R.choice(words); step=R.randint(1,5); a=R.randrange(26); b=R.randrange(26)
        if k==0:
            s=f'If every letter moves {step} places forward in the alphabet (Z wraps to A), how is {word} written?';ans=shift(word,step);opts=[ans]+[shift(word,j) for j in range(step+1,step+5)];ex=f'Shift each letter forward {step} places: {word} becomes {ans}.';t='Letter codes';rule='shift';p=[word,step]
        elif k==1:
            s=f'If each letter moves {step} places backwards (A wraps to Z), decode this code: {word}.';ans=shift(word,-step);opts=[ans]+[shift(word,-j) for j in range(step+1,step+5)];ex=f'Moving each letter back {step} gives {ans}.';t='Letter codes';rule='shift';p=[word,-step]
        elif k==2:
            vals=[alphabet[(a+j*step)%26] for j in range(4)];ans=alphabet[(a+4*step)%26];s=f'Complete the alphabet sequence (wrap after Z): {", ".join(vals)}, ?';opts=[ans]+[shift(ans,j) for j in range(1,5)];ex=f'Each letter advances by {step} places, so next is {ans}.';t='Letter sequences';rule='letter_seq';p=[a,step]
        elif k==3:
            # pair, one forward and one backward
            vals=[alphabet[(a+j*step)%26]+alphabet[(b-j*step)%26] for j in range(4)];ans=alphabet[(a+4*step)%26]+alphabet[(b-4*step)%26];s=f'Complete the paired-letter pattern (wrap around the alphabet): {", ".join(vals)}, ?';opts=[ans]+[shift(ans[0],j)+ans[1] for j in range(1,5)];ex=f'First letter moves forward {step}; second moves backward {step}. Next pair: {ans}.';t='Paired letter sequences';rule='pair_seq';p=[a,b,step]
        elif k==4:
            cat=R.randrange(len(categories)); inside=R.sample(categories[cat],4); other=R.choice([j for j in range(len(categories)) if j!=cat]); ans=R.choice(categories[other]); opts=inside+[ans]; R.shuffle(opts)
            return add('VR','Word relationships','Odd one out',d,f'Four of these words belong to the same group. Which does not? {", ".join(sorted(opts))}.',ans,opts,f'{", ".join(inside)} are {groupnames[cat]}; {ans} is not.',40)
        elif k==5:
            ans=''.join(sorted(word));s=f'Arrange all letters of {word} in alphabetical order, including repeated letters.';opts=[ans]+variants(ans)[:4];ex=f'Sort the letters A to Z to get {ans}.';t='Alphabetical order';rule='sort_letters';p=[word]
        elif k==6:
            # letter positions sum
            letters=''.join(R.sample(alphabet,3));ans=str(sum(alphabet.index(c)+1 for c in letters));s=f'Using A=1, B=2, …, Z=26, what is the total value of {letters}?';opts=[ans]+[str(int(ans)+j) for j in [-2,-1,1,2]];ex=' + '.join(str(alphabet.index(c)+1) for c in letters)+f' = {ans}.';t='Letter-number codes';rule='letter_sum';p=[letters]
        elif k==7:
            rel,pairs=R.choice(relations); (x,y),(z,ans)=R.sample(pairs,2); opts=[ans]+R.sample([v for u,v in pairs if v!=ans],4)
            return add('VR','Word relationships','Analogies',d,f'{x.capitalize()} is to {y} as {z} is to what?',ans,opts,f'The relationship is {rel}: {x} → {y}; {z} → {ans}.',45)
        elif k==8:
            # alphabetical ordering, select middle word
            choices=R.sample(words,5);ans=sorted(choices)[2];s=f'Put these five words in dictionary order. Which comes third? {", ".join(choices)}.';opts=choices;ex=f'In order: {", ".join(sorted(choices))}. The third word is {ans}.';t='Alphabetical order';rule='middle_word';p=choices
        else:
            # substitution via reverse alphabet (Atbash)
            ans=''.join(alphabet[25-alphabet.index(c)] for c in word);s=f'In a mirror alphabet code A becomes Z, B becomes Y, C becomes X, and so on. Encode {word}.';opts=[ans]+variants(ans)[:4];ex=f'Replace each letter by its opposite position in the alphabet: {ans}.';t='Letter substitutions';rule='mirror';p=[word]
        return add('VR',t,rule.replace('_',' ').title(),d,s,ans,opts,ex,35+(i%4)*5,rule,p)
    for k in range(10):family(75,lambda i,k=k:gen(k,i))
