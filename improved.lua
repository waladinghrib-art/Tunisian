--[[
Author: Contributer557 (me)

This was a personal work to standardize conjugation in Tunisian where Arabic verb form notations are stripped away and a new concept of "groups" or "categories" has been introduced which will account for all inherited, nativized, learned and non-adapted verbs. They are CVCC, CCVV, CCVC, CVVC, V1, V2, V3

The code uses an alternative standardized spelling designed by me, of course, then converts it to Wiktionary aeb spelling and a readable version of Arabic too with repurposing tashkil for the many missing vowel sounds.

The code accounts for conjugations in the active, passive, causative and passive causative voices as well as (under construction; the theory still developping) participles and verbal nouns
]]

-------- Package -------
local p = {};

--------- Hardcoded tools ------
local V = {
  ['a'] = true,
  ['e'] = true,
  ['i'] = true,
  ['o'] = true,
  ['u'] = true,
  ['ü'] = true,
};

local C = {
  ['b'] = true,
  ['d'] = true,
  ['f'] = true,
  ['g'] = true,
  ['h'] = true,
  ['j'] = true,
  ['k'] = true,
  ['l'] = true,
  ['m'] = true,
  ['n'] = true,
  ['p'] = true,
  ['q'] = true,
  ['r'] = true,
  ['s'] = true,
  ['t'] = true,
  ['v'] = true,
  ['w'] = true,
  ['y'] = true,
  ['z'] = true,
  ['ḏ'] = true,
  ['ḡ'] = true,
  ['ʕ'] = true,
  ['ʔ'] = true,
  ['ḥ'] = true,
  ['ḵ'] = true,
  ['š'] = true,
  ['ṯ'] = true,
  ['ḍ'] = true,
  ['ṣ'] = true,
  ['ṭ'] = true,
  ['ẓ'] = true,
};

local c = { ['b'] = 'ب', ['d'] = 'د', ['f'] = 'ف', ['g'] = 'ڨ', ['h'] = 'ه', ['j'] = 'ج', ['k'] = 'ك', ['l'] = 'ل', ['m'] = 'م', ['n'] = 'ن', ['p'] = 'پ', ['q'] = 'ق', ['r'] = 'ر', ['s'] = 'س', ['t'] = 'ت', ['v'] = 'ڥ', ['w'] = 'و', ['y'] = 'ي', ['z'] = 'ز', ['ḏ'] = 'ذ', ['ḡ'] = 'غ', ['ʕ'] = 'ع', ['ʔ'] = 'ء', ['ḥ'] = 'ح', ['ḵ'] = 'خ', ['š'] = 'ش', ['ṯ'] = 'ث', ['ḍ'] = 'ض', ['ṣ'] = 'ص', ['ṭ'] = 'ط', ['ẓ'] = 'ظ' };

local v = { ['a'] = 'َ', ['e'] = 'ِ', ['i'] = 'ٍ', ['o'] = 'ُ', ['u'] = 'ٰ', ['í'] = 'ِيّ', ['ú'] = 'ُوّ', ['ü'] = 'ٌ' };

local long = { ['ََ'] = 'َا', ['ِِ'] = 'ِا', ['ٍٍ'] = 'ِي', ['ُُ'] = 'ُو', ['ٌٌ'] = 'ٌو', ['ُٰ'] = 'ُو' };

local final = { ['ِ'] = 'ا', ['ُ'] = 'ُو', ['ٍ'] = 'ِي', ['َ'] = 'َا' };

local conv = { ['a'] = 'َ', ['e'] = 'ِ', ['ä'] = 'ً', ['i'] = 'ٍ', ['o'] = 'ُ', ['u'] = 'ٰ', ['í'] = 'ِيّ', ['ú'] = 'ُوّ', ['ü'] = 'ٌ', ['b'] = 'ب', ['d'] = 'د', ['f'] = 'ف', ['g'] = 'ڨ', ['h'] = 'ه', ['j'] = 'ج', ['k'] = 'ك', ['l'] = 'ل', ['m'] = 'م', ['n'] = 'ن', ['p'] = 'پ', ['q'] = 'ق', ['r'] = 'ر', ['s'] = 'س', ['t'] = 'ت', ['v'] = 'ڥ', ['w'] = 'و', ['y'] = 'ي', ['z'] = 'ز', ['ḏ'] = 'ذ', ['ḡ'] = 'غ', ['ʕ'] = 'ع', ['ʔ'] = 'ء', ['ḥ'] = 'ح', ['ḵ'] = 'خ', ['š'] = 'ش', ['ṯ'] = 'ث', ['ḍ'] = 'ض', ['ṣ'] = 'ص', ['ṭ'] = 'ط', ['ẓ'] = 'ظ' };

local RAA = {
  { "riit", "riit", "raa", "raat", "riine", "riito", "raaw" },
  { "nra", "tra", "yra", "tra", "nraaw", "traaw", "yraaw" },
  { "ḵanra", "ra", "ḵalyra", "ḵaltra", "ḵanraaw", "raaw", "ḵalyraaw" },
};

local JEE = {
  { "jiit", "jiit", "jee", "jeet", "jiine", "jiito", "jeew" },
  { "nji", "tji", "yji", "tji", "njiiw", "tjiiw", "yjiiw" },
  { "ḵanji", "iije", "ḵalyji", "ḵaltji", "ḵanjiiw", "iijeew", "ḵalyjiiw" },
};

local BEE = {
  { "biit", "biit", "bee", "beet", "biine", "biito", "beew" },
  { "neebe", "teebe", "yeebe", "teebe", "neebeew", "teebeew", "yeebeew" },
  { "eebe", "eebeew" },
};

local Common = {
  { "{t}t", "{t}t", "{v}", "{u}t", "{p}ne", "{p}to", "{q}o" },
  { "n{s}", "t{s}", "y{s}", "t{s}", "n{r}o", "t{r}o", "y{r}o" },
  { 'ḵan{ep}{s}', '{s}', 'ḵaly{s}', 'ḵalt{s}', 'ḵan{ep}{r}o', '{r}o', 'ḵaly{r}o' },
};

local KLEE = {
  { "kliit", "kliit", "klee", "kleet", "kliine", "kliito", "kleew" },
  { "neekel", "teekel", "yeekel", "teekel", "neeklo", "teeklo", "yeeklo" },
  { "ḵanneekel", "koul", "ḵalyeekel", "ḵalteekel", "ḵanneeklo", "koulo", "ḵalyeeklo" },
};

local KDEE = {
  { "ḵḏiit", "ḵḏiit", "ḵḏee", "ḵḏeet", "ḵḏiine", "ḵḏiito", "ḵḏeew" },
  { "neeḵeḏ", "teeḵeḏ", "yeeḵeḏ", "teeḵeḏ", "neeḵḏo", "teeḵḏo", "yeeḵḏo" },
  { "ḵanneeḵo", "ḵouḏ", "ḵalyeeḵo", "ḵalteeḵo", "ḵanneeḵḏo", "ḵouḏo", "ḵalyeeḵḏo" },
};

local WQOF = {
  { "wqoft", "wqoft", "wqof", "woqfet", "wqofne", "wqofto", "woqfo" },
  { "neeqef", "teeqef", "yeeqef", "teeqef", "neeqfo", "teeqfo", "yeeqfo" },
  { "ḵanneeqef", "eeqef", "ḵalyeeqef", "ḵalteeqef", "ḵanneeqfo", "eeqfo", "ḵalyeeqfo" },
};

local f = {
  ["klee"] = KLEE,
  ["ḵḏee"] = KDEE,
  ["raa"] = RAA,
  ["jee"] = JEE,
  ["wqof"] = WQOF,
  ["bee"] = BEE,
};

local fc = {
  ['raa'] = 'warra',
  ['jee'] = 'jayye',
  ['klee'] = 'wakkel',
  ['ḵḏee'] = 'waḵḵeḏ',
};

local fp = {
  ['traa'] = true,
  ['teklee'] = true,
  ['teḵḏee'] = true,
};

local g = {
  ["oa"] = { 'o', 'aa' },
  ["oi"] = { 'o', 'ii' },
  ['ee'] = { 'e', 'ee' },
  ['ou'] = { 'o', 'ou' },
  ['ei'] = { 'e', 'ii' },
};

local gc = {
  ["oa"] = 'w',
  ["oi"] = 'y',
  ['ee'] = 'y',
  ['ou'] = 'w',
  ['ei'] = 'y',
};

local irregulars = {
  ["klee"] = true,
  ["ḵḏee"] = true,
  ["raa"] = true,
  ["bee"] = true,
  ["jee"] = true,
  ["wqof"] = true,
};

local valid_groups = {
  ["CVCC"] = true,
  ["CCVC"] = true,
  ["CCVV"] = true,
  ["CCCVV"] = true,
  ["CVVC"] = true,
  ["V1"] = true,
  ["V2"] = true,
  ["V3"] = true,
  ["PCVCC"] = true,
  ["PCCVC"] = true,
  ["PCCVV"] = true,
  ["PCVVC"] = true,
  ["PV1"] = true,
  ["PV2"] = true,
  ["PV3"] = true,
  ["ECVCC"] = true,
  ["ECCVC"] = true,
  ["ECCVV"] = true,
  ["ECVVC"] = true,
  ["EV1"] = true,
  ["EV2"] = true,
  ["EV3"] = true,
};

---------- Helper functions =======
local function format(template, context)
  return (mw.ustring.gsub(template, "{(.-)}", function(key)
    return tostring(context[key] or "{" .. key .. "}");
  end));
end

------ SUBMODULE : STRESS -------

scale = {['V']=1, ['CV']=2, ['VC']=3, ['CVC']= 4, ['VV']=5, ['CVV']=6, ['VVC']=7, ['CVVC']=8}


--[[
local function characterize_reduced(syllable)
    --find the vowel
    local vowel
    for i in syllable:gmatch(".") do
        if V[i] then
          vowel = i
          break
        end
      end
    --onset-coda split, doesnt which side(s) the nucleus falls on
    local found, _ = string.find(syllable, vowel)
    local onset = mw.ustring.sub(syllable, 1, found-1)
    local coda = mw.ustring.sub(syllable, found)
    --characterize each
    onset = characterize(onset)
    coda = characterize(coda)
    --consonant count each
    local onset_count, coda_count = 0, 0

        for i in onset:gmatch(".") do
      if i == 'C' then
        onset_count = onset_count + 1
      end
    end

    for i in coda:gmatch(".") do
      if i == 'C' then
        coda_count = coda_count + 1
      end
    end
    
    while not string.find(onset, 'CC') or not strinf.find(coda, 'CC') do
        onset = mw.ustring.gsub(onset, 'CC','C')
        coda = mw.ustring.gsub(coda, 'CC', 'C')
    end

    --character, total_consonant, coda) per syllable
    return scale[onset+coda], onset_count+coda_count, coda_count
  end

local function hyphenation(word) --str -> dict{pos:syll}
    local aux = {}
    for i = 1, mw.ustring.len(word) do
      if V[mw.ustring.sub(word, i, i)] then --position of every single vowel
      table.insert(aux, i)
    end
  end
    L = {}
    i = 1
    while i<#aux do
        table.insert(aux[i])
        if aux[aux[i]+1] then
            i+=1 #if double-vowel, record only the first one
        i+=1
    
    d = {} #d = {pos : syll}
    
    slide = 0
    for i in range(len(L)-1): #now that's one position
        match L[i+1]-L[i]:
            case 2 | 3 | 4:
                d[L[i]] = word[slide:L[i+1]-1]
                slide = L[i+1]-1
            case 5:
                d[L[i]] = word[slide:L[i+1]-2]
                slide = L[i+1]-2
            case 1:
                pass
    d[L[-1]] = word[slide:]
    return L, d #{pos:syll}

def stress(word): #dict{pos:syll}
    L, d = hyphenation(word)
    shape = {key:characterize_reduced(value) for key, value in d.items()}
    seperated = list(word)
    if len(d)>1:
        X = sorted(d.keys())
        ultimate = X[-1]
        penultimate = X[-2]
        #comapre character, if equal then consonant count, if equal then coda
        acute = ' ́'[1]
        if shape[penultimate]>=shape[ultimate]:
            seperated.insert(penultimate+1, acute)
        else:
            seperated.insert(ultimate+1, acute)
    return ''.join(seperated)
  
-------- SUBMODULE: GROUPS ---------
local function characterize(verb)
  local character = '';

  for char in mw.ustring.gmatch(verb, '.') do
    local added = char;
    if C[char] then
      added = 'C';
    elseif V[char] then
      added = 'V';
    end
    character = character .. added;
  end
  return character;
end

local function group(verb, override)
  -- str -> str
  override = override or false;

  -- naughty empty input
  if verb == '' or verb == nil then
    return '';
  end

  -- lowercase everything
  verb = mw.ustring.lower(verb);

  -- irregular verbs
  if irregulars[verb] then
    return characterize(verb);
  end

  -- passive and estimative verb classifications

  --loop takes place when there is no override, when a verb starts with t or st
  --and is NEITHER passive or estimative, there is override and loop never takes place
  if not override then
    if mw.ustring.sub(verb, 1, 3) == "sta" then
      if mw.ustring.len(mw.ustring.sub(verb, 4)) == 3 then
        return "ECCVV"; -- stakfe -> sta- + kfee
      elseif group(mw.ustring.sub(verb, 4), true) ~= '' then
        return 'E' .. group(mw.ustring.sub(verb, 4), true);
      end
    elseif mw.ustring.sub(verb, 1, 2) == "st" and group(mw.ustring.sub(verb, 3), true) ~= '' then
      return 'E' .. group(mw.ustring.sub(verb, 3), true);
    elseif mw.ustring.sub(verb, 1, 2) == "te" and group(mw.ustring.sub(verb, 3), true) ~= '' then
      return 'P' .. group(mw.ustring.sub(verb, 3), true);
    elseif mw.ustring.sub(verb, 1, 1) == 't' and group(mw.ustring.sub(verb, 2), true) ~= '' then
      return 'P' .. group(mw.ustring.sub(verb, 2), true);
    end
  end
  -- regular 1 to 7 groups + CtCVV
  local c = characterize(verb);
  if mw.ustring.len(verb) == 4 or c == "CCCVV" then
    return c; -- CCCVV included
  elseif mw.ustring.len(verb) > 4 then
    -- CV, CVC,VVC
    if mw.ustring.sub(c, -2) == 'CV' then
      return 'V1';
    elseif mw.ustring.sub(c, -3) == 'CVC' then
      return 'V2';
    elseif mw.ustring.sub(c, -3) == 'VVC' then
      return 'V3';
    else
      return '';
    end
  else
    return '';
  end
end

-------- SUBMODULE: CONJUGATION ---------
local function valid(char)
  local test = true;
  local i = 1;
  while test and i <= mw.ustring.len(char) do
    test = ({ ['C'] = true, ['V'] = true })[mw.ustring.sub(char, i, i)];
    i = i + 1;
  end
  return test;
end

local generate;
local ep_generate;

ep_generate = function(verb, weak)
  -- non-past : r, s
  -- past : t, u, p, q
  local e = (C[mw.ustring.sub(verb, 1, 1)] and C[mw.ustring.sub(verb, 2, 2)]) and 'e' or '';
  local prefix;
  local NIL = { nil, nil, nil, nil, nil, nil, nil };
  if mw.ustring.sub(verb, 1, 3) == "sta" then
    if mw.ustring.len(mw.ustring.sub(verb, 4)) == 3 then
      verb = verb .. mw.ustring.sub(verb, -1, -1);
    end
    prefix = "sta";
    verb = mw.ustring.sub(verb, 4);
  elseif mw.ustring.sub(verb, 1, 2) == "st" then
    prefix = "st";
    verb = mw.ustring.sub(verb, 3);
  elseif mw.ustring.sub(verb, 1, 2) == "te" then
    prefix = "te";
    verb = mw.ustring.sub(verb, 3);
  elseif mw.ustring.sub(verb, 1, 1) == "t" then
    prefix = "t";
    verb = mw.ustring.sub(verb, 2);
  else
    return NIL;
  end
  --if verb in fp: return fp[verb]
  -- teqraa -> netqra; traa -> netra; stfeed -> nestfeed; stagref -> nestagref; glee -> stagle -> nestagle
  -- tekteb -> netkteb/
  local p, q, r, s, t, u, v = unpack(generate(verb, weak, true));
  if prefix == "te" or prefix == 't' then
    --automatically implies stem verb is CC-initial resp. CV-initial (maybe V-initial i'll investigate)
    s = "et" .. verb; -- qraa, kteb, staad, hatt, qaal, gadde, facter
    r = "et" .. q;
  elseif prefix == "st" then
    s = "est" .. verb; -- hatt, qaal, gadde, facter
    r = "est" .. q;
  else
    s = "esta" .. verb; --dgaa -> sta dga, hmel -> sta hmel
    r = "esta" .. q;
  end

  local function pre(x)
    if V[mw.ustring.sub(prefix, -1)] then
      if C[mw.ustring.sub(x, 1, 1)] and V[mw.ustring.sub(x, 2, 2)] then
        return mw.ustring.sub(prefix, 1, -2) .. x;
      end
      return prefix .. x;
    end
    return prefix .. x;
  end

  p = pre(p);
  q = pre(q);
  -- klee -> etteekel
  if group(verb) == "CCVV" then
    if f[verb] then
      r = format('ettee{a}{b}', { a = mw.ustring.sub(verb, 1, 1), b = mw.ustring.sub(verb, 2, 2) });
      s = format('ettee{a}e{b}', { a = mw.ustring.sub(verb, 1, 1), b = mw.ustring.sub(verb, 2, 2) });
    else s = mw.ustring.sub(s, 1, -2); v = mw.ustring.sub(v, 1, -2);
    end
  end
  t = pre(t);
  u = pre(u);
  v = pre(v);

  return { p, q, r, s, t, u, v };
end;

generate = function(verb, weak, override)

  if f[verb] then
    local match = {
      ["raa"] = { "rii", "raa", "raa", "ra", "rii", "raa", verb },
      ["jee"] = { "jii", "jee", "jii", "ji", "jii", "jee", verb },
      ["bee"] = { "bii", "bee", "eebee", "eebe", "bii", "bee", verb },
      ["klee"] = { "klii", "klee", "eekl", "eekel", "klii", "klee", verb },
      ["ḵḏee"] = { "ḵḏii", "ḵḏee", "eeḵḏ", "eeḵeḏ", "ḵḏii", "ḵḏee", verb },
      ["wqof"] = { verb, "woqf", "eeqf", "eeqef", verb, "woqfe", verb },
    };
    return match[verb];
  end

  local gr = group(verb, override);
  local p, q, r, s, t, u, a, b, c, d, k, x;
  local v = verb;
  local e = (C[mw.ustring.sub(verb, 1, 1)] and C[mw.ustring.sub(verb, 2, 2)]) and 'e' or '';
  if ({ ['E'] = true, ['P'] = true })[mw.ustring.sub(gr, 1, 1)] then
    p, q, r, s, t, u, v = unpack(ep_generate(verb, weak));
  elseif mw.ustring.len(verb) == 4 or gr == "CCCVV" then
    if gr == "CCCVV" then
      a, k, b, c, d = mw.ustring.match(verb, ("(.)"):rep(5));
      a = a .. k;
    else
      a, b, c, d = mw.ustring.match(verb, ("(.)"):rep(4));
    end
    if gr == "CVCC" then
      t = verb .. "ii";
      p = verb .. "ii";
      u = verb .. 'e';
      q = verb;
      r = a .. weak .. c .. d;
      s = a .. weak .. c .. d;
    elseif gr == "CCVC" then
      if c ~= 'a' then
        weak = c;
      end
      t = verb;
      p = verb;
      u = a .. c .. b .. d .. 'e'; --metathesis
      q = a .. c .. b .. d;
      r = weak .. a .. b .. d;
      s = weak .. a .. b .. 'e' .. d;
    elseif gr == "CCVV" or gr == "CCCVV" then
      x = (weak == 'a') and 'a' or 'e';
      t = a .. b .. "ii";
      p = a .. b .. "ii";
      u = verb;
      q = verb;
      r = x .. a .. b .. weak:rep(2);
      s = x .. a .. b .. weak;
    elseif gr == "CVVC" then
      local wp, wnp = unpack(g[weak]);
      u = verb .. 'e';
      q = verb;
      t = a .. wp .. d;
      p = a .. wp .. d;
      r = a .. wnp .. d;
      s = a .. wnp .. d;
    end
  else
    if gr == "V1" then
      local a, b = mw.ustring.sub(verb, 1, -2), mw.ustring.sub(verb, -1, -1);
      t = a .. "ii";
      p = a .. "ii";
      u = a .. b:rep(2);
      q = a .. b:rep(2);
      r = e .. a .. "ii";
      s = e .. a .. 'i';
    elseif gr == "V2" then
      local a, b, c = mw.ustring.sub(verb, 1, -3), mw.ustring.sub(verb, -2, -2), mw.ustring.sub(verb, -1, -1);
      t = verb;
      p = verb;
      u = a .. c .. 'e';
      q = a .. c;
      r = e .. a .. c;
      s = e .. verb;
    elseif gr == "V3" then
      local a, b, c, d = mw.ustring.sub(verb, 1, -4), mw.ustring.sub(verb, -3, -3), mw.ustring.sub(verb, -2, -2), mw.ustring.sub(verb, -1, -1);
      t = a .. c .. d;
      p = a .. c .. d;
      u = verb .. 'e';
      q = verb;
      r = e .. verb;
      s = e .. verb;
    end
  end

  return { p, q, r, s, t, u, v };
end;

local function refined(word, v)


  --dipthong collapse
  for glide = 2, mw.ustring.len(word) do
    if ({ ['e'] = true, ['o'] = true })[mw.ustring.sub(word, glide - 1, glide - 1)] and ({ ['w'] = true, ['y'] = true })[mw.ustring.sub(word, glide, glide)] then
      if glide > 2 then
        if mw.ustring.sub(word, glide - 2, glide - 2) ~= mw.ustring.sub(word, glide - 1, glide - 1) then
          word = mw.ustring.gsub(word, (mw.ustring.sub(word, glide - 1, glide - 1) .. 'w'), 'ou');
          word = mw.ustring.gsub(word, (mw.ustring.sub(word, glide - 1, glide - 1) .. 'y'), 'ii');
        end
      end
    end
  end


  if mw.ustring.sub(word, -1, -1) == 'o' and V[mw.ustring.sub(word, -2, -2)] then
    word = mw.ustring.sub(word, 1, -2) .. 'w'; -- vowel + w and consonant + o
  end

  for pos_laryngeal = 3, mw.ustring.len(word) do
    if word[pos_laryngeal - 2] ~= word[pos_laryngeal - 1] and word[pos_laryngeal - 1] == 'e' and ({ ['ḥ'] = true, ['ʕ'] = true })[word[pos_laryngeal]] then
      --eeʕ cannot become eaʕ
      word = mw.ustring.gsub(mw.ustring.gsub(word, 'eḥ', 'aḥ'), 'eʕ', 'aʕ');
    end
  end

  ---ok lowkey this section only concerns orthographic spelling, not wikipedia's
  local function fill(v)
    local d = {};
    local i = 1;
    local j = 1;
    while i < mw.ustring.len(v) + 1 do
      if i ~= mw.ustring.len(v) and mw.ustring.sub(v, i, i) == 'c' then
        d[j] = { mw.ustring.sub(v, i + 1, i + 1), i };
        j = j + 1;
      end
      i = i + 1;
    end
    return d;
  end

  local d = fill(v);
  local d_aux = fill(word);

  local L = {};
  for char in mw.ustring.gmatch(word, ".") do
    table.insert(L, char);
  end

  for j = 1, math.min(#d, #d_aux) do
    if (d[j][1] == 'e' or d[j][1] == 'i') and not (d_aux[j][1] == 'e' or d_aux[j][1] == 'i') then
      L[d_aux[j][2]] = 's';
    elseif not (d[j][1] == 'e' or d[j][1] == 'i') and (d_aux[j][1] == 'e' or d_aux[j][1] == 'i') then
      L[d_aux[j][2]] = 'k';
    end
  end

  return table.concat(L);
end

-- --------- Main Functions -----------
local function conjugate(verb, weak, override)
  -- str -> list
  weak = weak or '';
  override = override or false;

  if f[verb] then
    return f[verb];
  end

  local p, q, r, s, t, u, v = unpack(generate(verb, weak, override));

  --imperative completion diagram
  local ep = V[mw.ustring.sub(s, 1, 1)] and 'n' or '';

  local final = {};
  for _, j in ipairs(Common) do
    local i_packet = {};
    for _, i in ipairs(j) do
      table.insert(i_packet, refined(format(i, { p = p, q = q, r = r, s = s, t = t, u = u, v = v, ep = ep }), v));
    end
    table.insert(final, i_packet);
  end
  return final;
end

local function causative(verb, weak, override)
  -- str -> str
  weak = weak or '';
  override = override or false;
  local gr = group(verb, override);
  if mw.ustring.len(verb) == 4 then
    local a, b, c, d = mw.ustring.sub(verb, 1, 1), mw.ustring.sub(verb, 2, 2), mw.ustring.sub(verb, 3, 3), mw.ustring.sub(verb, 4, 4);
    if gr == "CVCC" or gr == "CCVC" then
      if C[b] then
        return format("{a}a{b}{b}e{d}", { a = a, b = b, d = d });
      else
        return format("{a}a{c}{c}e{d}", { a = a, c = c, d = d });
      end
    elseif gr == "CCVV" then
      return format("{a}a{b}{b}{c}", { a = a, b = b, c = c });
    else
      return format("{a}a{x}{x}e{d}", { a = a, x = gc[weak], d = d });
    end
  end
end

local function passive(verb)
  if V[mw.ustring.sub(verb, 1, 1)] then
    return "tt" .. verb;
  end
  local e = C[mw.ustring.sub(verb, 2, 2)] and 'e' or '';
  return 't' .. e .. verb;
end

local function estimative(verb, override)
  override = override or false;
  local gr = group(verb, override);
  local a = (C[mw.ustring.sub(verb, 1, 1)] and C[mw.ustring.sub(verb, 2, 2)]) and 'a' or '';
  return (gr == "CCVV") and ('st' .. a .. mw.ustring.sub(verb, 1, -2)) or ('st' .. a .. verb);
end

------- One last verification -------
local function verify_verb(gr, verb, weak, override)
  if gr == '' or not valid(characterize(verb)) then
    return "Verb failed to be classified by submodule \"groups\"";
  elseif not valid_groups[gr] and not irregulars[verb] and not fp[verb] then
    return format("Verb {v} follows an unknown group <{gr}>", { v = verb, gr = gr });
  end
end

----- Transliteration --------
local function lattoar(answer, fa, inf)
  if answer == nil then
    return "—";
  end
  local x = tostring(answer);
  local chars = {};
  for i = 1, mw.ustring.len(x) do
    local j = mw.ustring.sub(x, i, i);
    chars[i] = conv[j] or j;
  end
  x = table.concat(chars);
  local first_char = mw.ustring.sub(x, 1, 1);
  local is_vowel = false;
  for _, val in pairs(v) do
    if first_char == val then
      is_vowel = true;
      break;
    end
  end
  if is_vowel then
    x = 'ا' .. x;
  end
  for _, i in pairs(c) do
    x = mw.ustring.gsub(x, i .. i, i .. 'ّ');
  end
  for i, long_val in pairs(long) do
    x = mw.ustring.gsub(x, i, long_val);
  end
  local last_char = mw.ustring.sub(x, -1);
  if final[last_char] then
    x = mw.ustring.sub(x, 1, -2) .. final[last_char];
  end
  last_char = mw.ustring.sub(x, -1);
  if last_char == "ا" and (fa or fa ~= nil) and inf then
    x = mw.ustring.sub(x, 1, -2) .. "ى";
  end
  if last_char == "ا" and tonumber(fa) == 2 and inf == nil then
    x = mw.ustring.sub(x, 1, -2) .. 'ة';
  end
  if last_char == 'و' then
    x = mw.ustring.sub(x, 1, -2) .. 'وا';
  end
  x = mw.ustring.gsub(x, 'اِا', 'آ');
  x = mw.ustring.gsub(x, 'اُو', 'او');
  x = mw.ustring.gsub(x, 'يُو', 'يو');
  if first_char == "" then
    x = mw.ustring.gsub(x, '', 'ا');
  end
  return x;
end

local function lattolat(val)
  if val == nil then
    return "—";
  end
  val = mw.ustring.gsub(mw.ustring.gsub(val, "í", "eyy"), "ú", "oww");
  val = mw.ustring.gsub(mw.ustring.gsub(mw.ustring.gsub(mw.ustring.gsub(mw.ustring.gsub(val, "ou", "ū"), "aa", "ā"), "ii", "ī"), "ee", "ē"), 'oo', 'ō');
  local short = { ['ā'] = 'a', ['ē'] = 'e', ['ū'] = 'u', ['ī'] = 'i' };
  local last = mw.ustring.sub(val, -1);
  if last == 'e' then
    val = mw.ustring.sub(val, 1, -2) .. 'ə';
  end
  local ndtolast = mw.ustring.sub(val, -2, -2);
  if last == 'o' then
    local replc = short[ndtolast] and 'w' or 'u';
    val = mw.ustring.sub(val, 1, -2) .. replc;
  elseif short[last] then
    val = mw.ustring.sub(val, 1, -2) .. short[last];
  end
  return val;
end

local function fill(X, am)
  local X_lat, X_ar, X_latar = {}, {}, {};
  for j, row in ipairs(X) do
    X_lat[j], X_ar[j] = {}, {};
    for i, val in ipairs(row) do
      local inf = (i == 1 or i == 2 or i == 3 or i == 4);
      X_ar[j][i] = lattoar(val, am, inf);
      X_lat[j][i] = lattolat(val);
    end
  end
  table.insert(X_latar, X_lat);
  table.insert(X_latar, X_ar);
  return X_latar;
end

local function set(verb)
  if verb == nil then
    return nil;
  end
  -- f -> f^-1
  local value_to_key = {};
  for key, val in pairs(c) do
    value_to_key[val] = key;
  end
  local newverb = "";
  local chars = {};
  for char in mw.ustring.gmatch(verb, ".") do
    table.insert(chars, char);
  end
  for i = 1, #chars do
    local char = chars[i];
    newverb = newverb .. (value_to_key[char] or char);
  end
  return newverb;
end

-------- Main ---------
function p.main(frame)
  local args = frame:getParent().args;

  local function get_arg(name, position)
    local value = args[name];
    if value == nil then
      value = args[position];
    end
    return value ~= "" and value or nil;
  end

  local verb = get_arg("verb", 1);
  local weak = get_arg("weak", 2);
  local override = get_arg("override", 3);
  local px = get_arg("px", 4);
  local cx = get_arg("cx", 5);
  local am = get_arg("am", 6);
  local vn = get_arg("vn", 7);

  local template_name = "aeb-conj/table";

  verb = set(verb);

  local gr = group(verb, override);
  local actives, passives, causatives, pcausatives;
  local ok, ok_causative = verify_verb(gr, verb, weak, override), nil;
  local causative_verb;

  local actives_lat, actives_ar;
  local passives_lat, passives_ar;
  local causatives_lat, causatives_ar;
  local pcausatives_lat, pcausatives_ar;

  if cx then
    if irregulars[verb] then
      causative_verb = fc[verb];
      if not causative_verb then
        ok_causative = "This irregular verb does not have a causative form";
      end
    else
      causative_verb = causative(verb, weak, override);
      if not causative_verb then
        ok_causative = "V1, V2, V3 and CtCVV are not assigned causative forms";
      end
    end

    if causative_verb then
      ok_causative = verify_verb(
        group(causative_verb, override),
        causative_verb,
        weak,
        override
      );
    end
  end
  if ok ~= nil then
    --there was an error string assigned
    return ok;
  else
    if ok_causative ~= nil then
      --or this one assigned an error string
      return ok_causative;
    else
      actives = conjugate(verb, weak, override);
      actives_lat, actives_ar = unpack(fill(actives, am));
      if px then
        passives = conjugate(passive(verb), weak, override);
        passives_lat, passives_ar = unpack(fill(passives, am));
      end
      if cx then
        causatives = conjugate(causative_verb, weak, override);
        causatives_lat, causatives_ar = unpack(fill(causatives, am));
        
        pcausatives = conjugate(passive(causative_verb), weak, override);
        pcausatives_lat, pcausatives_ar = unpack(fill(pcausatives, am));
      end
    end
  end

  --- 3-letter irregular verbs need to extrapolated to a 4-letter pattern
  --- although it isn't meaningful, it serves as a moderate anchor
  if gr == 'CVV' then
    if verb == 'jee' then
      gr = 'CVVC'; ---jee
    else
      gr = 'CCVV'; --raa, bee
    end
  end

  local t_args = {
    ["verb"] = actives_ar[1][3],
    ["group"] = gr,
    ["past-1st-s"] = actives_ar[1][1],
    ["past-1st-str"] = actives_lat[1][1],
    ["past-2nd-s"] = actives_ar[1][2],
    ["past-2nd-str"] = actives_lat[1][2],
    ["past-3rd-sm"] = actives_ar[1][3],
    ["past-3rd-smtr"] = actives_lat[1][3],
    ["past-3rd-sf"] = actives_ar[1][4],
    ["past-3rd-sftr"] = actives_lat[1][4],
    ["past-1st-p"] = actives_ar[1][5],
    ["past-1st-ptr"] = actives_lat[1][5],
    ["past-2nd-p"] = actives_ar[1][6],
    ["past-2nd-ptr"] = actives_lat[1][6],
    ["past-3rd-p"] = actives_ar[1][7],
    ["past-3rd-ptr"] = actives_lat[1][7],
    ["non-past-1st-s"] = actives_ar[2][1],
    ["non-past-1st-str"] = actives_lat[2][1],
    ["non-past-2nd-s"] = actives_ar[2][2],
    ["non-past-2nd-str"] = actives_lat[2][2],
    ["non-past-3rd-sm"] = actives_ar[2][3],
    ["non-past-3rd-smtr"] = actives_lat[2][3],
    ["non-past-3rd-sf"] = actives_ar[2][4],
    ["non-past-3rd-sftr"] = actives_lat[2][4],
    ["non-past-1st-p"] = actives_ar[2][5],
    ["non-past-1st-ptr"] = actives_lat[2][5],
    ["non-past-2nd-p"] = actives_ar[2][6],
    ["non-past-2nd-ptr"] = actives_lat[2][6],
    ["non-past-3rd-p"] = actives_ar[2][7],
    ["non-past-3rd-ptr"] = actives_lat[2][7],
    ["imperative-1st-s"] = actives_ar[3][1],
    ["imperative-1st-str"] = actives_lat[3][1],
    ["imperative-2nd-s"] = actives_ar[3][2],
    ["imperative-2nd-str"] = actives_lat[3][2],
    ["imperative-3rd-sm"] = actives_ar[3][3],
    ["imperative-3rd-smtr"] = actives_lat[3][3],
    ["imperative-3rd-sf"] = actives_ar[3][4],
    ["imperative-3rd-sftr"] = actives_lat[3][4],
    ["imperative-1st-p"] = actives_ar[3][5],
    ["imperative-1st-ptr"] = actives_lat[3][5],
    ["imperative-2nd-p"] = actives_ar[3][6],
    ["imperative-2nd-ptr"] = actives_lat[3][6],
    ["imperative-3rd-p"] = actives_ar[3][7],
    ["imperative-3rd-ptr"] = actives_lat[3][7],
    ["vn"] = lattoar(set(vn), 2),
    ["vntr"] = lattolat(set(vn)),
  };
  if px then
    for k, v in pairs({
      ["passive-past-1st-s"] = passives_ar[1][1],
      ["passive-past-1st-str"] = passives_lat[1][1],
      ["passive-past-2nd-s"] = passives_ar[1][2],
      ["passive-past-2nd-str"] = passives_lat[1][2],
      ["passive-past-3rd-sm"] = passives_ar[1][3],
      ["passive-past-3rd-smtr"] = passives_lat[1][3],
      ["passive-past-3rd-sf"] = passives_ar[1][4],
      ["passive-past-3rd-sftr"] = passives_lat[1][4],
      ["passive-past-1st-p"] = passives_ar[1][5],
      ["passive-past-1st-ptr"] = passives_lat[1][5],
      ["passive-past-2nd-p"] = passives_ar[1][6],
      ["passive-past-2nd-ptr"] = passives_lat[1][6],
      ["passive-past-3rd-p"] = passives_ar[1][7],
      ["passive-past-3rd-ptr"] = passives_lat[1][7],
      ["passive-non-past-1st-s"] = passives_ar[2][1],
      ["passive-non-past-1st-str"] = passives_lat[2][1],
      ["passive-non-past-2nd-s"] = passives_ar[2][2],
      ["passive-non-past-2nd-str"] = passives_lat[2][2],
      ["passive-non-past-3rd-sm"] = passives_ar[2][3],
      ["passive-non-past-3rd-smtr"] = passives_lat[2][3],
      ["passive-non-past-3rd-sf"] = passives_ar[2][4],
      ["passive-non-past-3rd-sftr"] = passives_lat[2][4],
      ["passive-non-past-1st-p"] = passives_ar[2][5],
      ["passive-non-past-1st-ptr"] = passives_lat[2][5],
      ["passive-non-past-2nd-p"] = passives_ar[2][6],
      ["passive-non-past-2nd-ptr"] = passives_lat[2][6],
      ["passive-non-past-3rd-p"] = passives_ar[2][7],
      ["passive-non-past-3rd-ptr"] = passives_lat[2][7],
      ["passive-imperative-1st-s"] = passives_ar[3][1],
      ["passive-imperative-1st-str"] = passives_lat[3][1],
      ["passive-imperative-2nd-s"] = passives_ar[3][2],
      ["passive-imperative-2nd-str"] = passives_lat[3][2],
      ["passive-imperative-3rd-sm"] = passives_ar[3][3],
      ["passive-imperative-3rd-smtr"] = passives_lat[3][3],
      ["passive-imperative-3rd-sf"] = passives_ar[3][4],
      ["passive-imperative-3rd-sftr"] = passives_lat[3][4],
      ["passive-imperative-1st-p"] = passives_ar[3][5],
      ["passive-imperative-1st-ptr"] = passives_lat[3][5],
      ["passive-imperative-2nd-p"] = passives_ar[3][6],
      ["passive-imperative-2nd-ptr"] = passives_lat[3][6],
      ["passive-imperative-3rd-p"] = passives_ar[3][7],
      ["passive-imperative-3rd-ptr"] = passives_lat[3][7],
    }) do
      t_args[k] = v;
    end
  end

  if cx then
    for k, v in pairs({
      ["causative-past-1st-s"] = causatives_ar[1][1],
      ["causative-past-1st-str"] = causatives_lat[1][1],
      ["causative-past-2nd-s"] = causatives_ar[1][2],
      ["causative-past-2nd-str"] = causatives_lat[1][2],
      ["causative-past-3rd-sm"] = causatives_ar[1][3],
      ["causative-past-3rd-smtr"] = causatives_lat[1][3],
      ["causative-past-3rd-sf"] = causatives_ar[1][4],
      ["causative-past-3rd-sftr"] = causatives_lat[1][4],
      ["causative-past-1st-p"] = causatives_ar[1][5],
      ["causative-past-1st-ptr"] = causatives_lat[1][5],
      ["causative-past-2nd-p"] = causatives_ar[1][6],
      ["causative-past-2nd-ptr"] = causatives_lat[1][6],
      ["causative-past-3rd-p"] = causatives_ar[1][7],
      ["causative-past-3rd-ptr"] = causatives_lat[1][7],
      ["causative-non-past-1st-s"] = causatives_ar[2][1],
      ["causative-non-past-1st-str"] = causatives_lat[2][1],
      ["causative-non-past-2nd-s"] = causatives_ar[2][2],
      ["causative-non-past-2nd-str"] = causatives_lat[2][2],
      ["causative-non-past-3rd-sm"] = causatives_ar[2][3],
      ["causative-non-past-3rd-smtr"] = causatives_lat[2][3],
      ["causative-non-past-3rd-sf"] = causatives_ar[2][4],
      ["causative-non-past-3rd-sftr"] = causatives_lat[2][4],
      ["causative-non-past-1st-p"] = causatives_ar[2][5],
      ["causative-non-past-1st-ptr"] = causatives_lat[2][5],
      ["causative-non-past-2nd-p"] = causatives_ar[2][6],
      ["causative-non-past-2nd-ptr"] = causatives_lat[2][6],
      ["causative-non-past-3rd-p"] = causatives_ar[2][7],
      ["causative-non-past-3rd-ptr"] = causatives_lat[2][7],
      ["causative-imperative-1st-s"] = causatives_ar[3][1],
      ["causative-imperative-1st-str"] = causatives_lat[3][1],
      ["causative-imperative-2nd-s"] = causatives_ar[3][2],
      ["causative-imperative-2nd-str"] = causatives_lat[3][2],
      ["causative-imperative-3rd-sm"] = causatives_ar[3][3],
      ["causative-imperative-3rd-smtr"] = causatives_lat[3][3],
      ["causative-imperative-3rd-sf"] = causatives_ar[3][4],
      ["causative-imperative-3rd-sftr"] = causatives_lat[3][4],
      ["causative-imperative-1st-p"] = causatives_ar[3][5],
      ["causative-imperative-1st-ptr"] = causatives_lat[3][5],
      ["causative-imperative-2nd-p"] = causatives_ar[3][6],
      ["causative-imperative-2nd-ptr"] = causatives_lat[3][6],
      ["causative-imperative-3rd-p"] = causatives_ar[3][7],
      ["causative-imperative-3rd-ptr"] = causatives_lat[3][7],

      ["pcausative-past-1st-s"] = pcausatives_ar[1][1],
      ["pcausative-past-1st-str"] = pcausatives_lat[1][1],
      ["pcausative-past-2nd-s"] = pcausatives_ar[1][2],
      ["pcausative-past-2nd-str"] = pcausatives_lat[1][2],
      ["pcausative-past-3rd-sm"] = pcausatives_ar[1][3],
      ["pcausative-past-3rd-smtr"] = pcausatives_lat[1][3],
      ["pcausative-past-3rd-sf"] = pcausatives_ar[1][4],
      ["pcausative-past-3rd-sftr"] = pcausatives_lat[1][4],
      ["pcausative-past-1st-p"] = pcausatives_ar[1][5],
      ["pcausative-past-1st-ptr"] = pcausatives_lat[1][5],
      ["pcausative-past-2nd-p"] = pcausatives_ar[1][6],
      ["pcausative-past-2nd-ptr"] = pcausatives_lat[1][6],
      ["pcausative-past-3rd-p"] = pcausatives_ar[1][7],
      ["pcausative-past-3rd-ptr"] = pcausatives_lat[1][7],
      ["pcausative-non-past-1st-s"] = pcausatives_ar[2][1],
      ["pcausative-non-past-1st-str"] = pcausatives_lat[2][1],
      ["pcausative-non-past-2nd-s"] = pcausatives_ar[2][2],
      ["pcausative-non-past-2nd-str"] = pcausatives_lat[2][2],
      ["pcausative-non-past-3rd-sm"] = pcausatives_ar[2][3],
      ["pcausative-non-past-3rd-smtr"] = pcausatives_lat[2][3],
      ["pcausative-non-past-3rd-sf"] = pcausatives_ar[2][4],
      ["pcausative-non-past-3rd-sftr"] = pcausatives_lat[2][4],
      ["pcausative-non-past-1st-p"] = pcausatives_ar[2][5],
      ["pcausative-non-past-1st-ptr"] = pcausatives_lat[2][5],
      ["pcausative-non-past-2nd-p"] = pcausatives_ar[2][6],
      ["pcausative-non-past-2nd-ptr"] = pcausatives_lat[2][6],
      ["pcausative-non-past-3rd-p"] = pcausatives_ar[2][7],
      ["pcausative-non-past-3rd-ptr"] = pcausatives_lat[2][7],
      ["pcausative-imperative-1st-s"] = pcausatives_ar[3][1],
      ["pcausative-imperative-1st-str"] = pcausatives_lat[3][1],
      ["pcausative-imperative-2nd-s"] = pcausatives_ar[3][2],
      ["pcausative-imperative-2nd-str"] = pcausatives_lat[3][2],
      ["pcausative-imperative-3rd-sm"] = pcausatives_ar[3][3],
      ["pcausative-imperative-3rd-smtr"] = pcausatives_lat[3][3],
      ["pcausative-imperative-3rd-sf"] = pcausatives_ar[3][4],
      ["pcausative-imperative-3rd-sftr"] = pcausatives_lat[3][4],
      ["pcausative-imperative-1st-p"] = pcausatives_ar[3][5],
      ["pcausative-imperative-1st-ptr"] = pcausatives_lat[3][5],
      ["pcausative-imperative-2nd-p"] = pcausatives_ar[3][6],
      ["pcausative-imperative-2nd-ptr"] = pcausatives_lat[3][6],
      ["pcausative-imperative-3rd-p"] = pcausatives_ar[3][7],
      ["pcausative-imperative-3rd-ptr"] = pcausatives_lat[3][7],
    }) do
      t_args[k] = v;
    end
  end
  return frame:expandTemplate { title = template_name, args = t_args };
end
return p;