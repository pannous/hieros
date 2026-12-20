/Users/me/Documents/uruk_egypt.nosync/texts/voynich helps in the decipherment or understanding of the Voynich script.  

Stay in that folder. Don't go to the root folder, except for  

./voynich.abc => ../../abc/voynich.abc (eva Mapping with notes)  
./voynich.md => /Users/me/uruk_egypt/docs/voynich.md unsorted notes about possible approaches and facts  

Some relevant files are  

voynich.eva.pure.txt all folios in the eva encoding  
voynich.unicode.txt all folios in the unicode encoding (PUA)  
voynich.v101.pure.txt all folios in the v101 encoding (Not used here)  

FACTS:  
Whatever this document is, it is not directly a European language.  
Many elements are certainly European, but might be understood as a conversion between European and an unknown system, So everything needs to be understood "in the light of" the Central European context of ≈  


# Structure  
voynich.zl3b.txt               Zandbergen ZL 3b (2025), IVTFF 2.0 with paragraph markup <%> … <$>; used by probes  
voynich.eva.txt                older IVTFF transcription with page variables ($I illustration, $L Currier language, $H hand, $Q quire) and locus types (P paragraph, L label, C circular, R radial)  
number_abc_mapping.txt         "the alphabet" (our name): the 17/18 f57v ring signs dividing a season; the user's tentative letter values (󿐔=0 󿐚=a 󿐉=b 󿐃=c …)  

probes/                        scripts only, no findings  
  voynich_corpus.py            parser + claim checker: `python3 probes/voynich_corpus.py REGEX --by L --where locus=P`  
  alphabet_spell.py            decode words with the ring alphabet, search Latin-letter patterns  
  ring_sign_profile.py         frequency and word position of each ring sign  
  variant_merge.py             word inventory after merging likely spelling variants (monosyllable test)  

notes/                         Claude's notes; never write into the user's notes (voynich.md, notes_and_opinions.txt, docs/)  
  facts.md                     verified facts only: forum claims enter after checking with voynich_corpus.py or a 2nd independent source  
  beliefs.md                   what the user and Claude believe, tagged (U) (C) (U+C), each with its reason  
  theories.md                  short index of good open theories → one file each in notes/theories/  
  <topic>.md                   positive findings of a task (e.g. ring_alphabet_spelling.md)  
  Negatives/                   all negative findings, same file name as the positive note  
    facts.md                   checked claims that do not hold  
    bad_theories.md            theories we don't follow and refuted ones, one short reason each → details in Negatives/theories/  
