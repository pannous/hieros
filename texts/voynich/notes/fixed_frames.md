# Runs of three word families that come more often than chance  
Made by `probes/genre_patterns.py --frames`. Front marks, vowel length and the -d- of -dy ignored.  

| text | lines | frames above every stirred version | lines with one | places in repeated runs | stirred |  
|---|---|---|---|---|---|  
| Voynich | 5372 | 28 | 6% | 663 | 298 |  
| 傷寒論, characters | 8264 | 312 | 30% | 4004 | 434 |  

neighbours = what the two pairs explain without a fixed frame.  

| frame | count | neighbours | stirred | most | examples |  
|---|---|---|---|---|---|  
| **tey kain shey** 󿐣󿐆󿐗 󿐢󿐐󿐀󿐁 󿐊󿐏󿐆󿐗 | 7 | 1.7 | 1.3 | 5 | f77r.11 qoteedy qokaiin shedy; f77r.14 qoteedy qokaiin shedy; f77r.20 qoteey qokain sheey; f80v.8 olteedy qokaiin shedy |  
| **shey ol shey** 󿐊󿐏󿐆󿐗 󿐔󿐚 󿐊󿐏󿐆󿐗 | 6 | 1.4 | 1.7 | 5 | f75v.41 shey ol shey; f77v.30 shey ol sheey; f78v.22 shey ol shedy; f78v.24 shedy ol sheedy |  
| **shey kar shey** 󿐊󿐏󿐆󿐗 󿐢󿐐󿐃 󿐊󿐏󿐆󿐗 | 6 | 1.4 | 0.8 | 3 | f39v.7 shedy qokar sheedy; f66r.65 shedy okar shedy; f76r.29 shedy qokar shedy; f76r.52 lsheedy okar shedy |  
| **kain shey kain** 󿐢󿐐󿐀󿐁 󿐊󿐏󿐆󿐗 󿐢󿐐󿐀󿐁 | 16 | 6.4 | 3.3 | 10 | f75v.47 qokain olshey qokain; f76r.45 okain shey qokaiin; f77r.35 qokain sheedy qokaiin; f80r.30 qokain shedy okaiin |  
| **shey key shey** 󿐊󿐏󿐆󿐗 󿐢󿐆󿐗 󿐊󿐏󿐆󿐗 | 12 | 4.7 | 4.8 | 10 | f76r.6 shedy qokedy sheey; f78r.8 shedy ykedy shedy; f82r.30 shedy qokeey lshedy; f83r.28 sheey qokedy shedy |  
| **ol shey key** 󿐔󿐚 󿐊󿐏󿐆󿐗 󿐢󿐆󿐗 | 15 | 6.5 | 1.8 | 5 | f75r.5 ol olsheedy qokeey; f75v.47 ol shedy qokedy; f76r.56 ol shedy qokeey; f77v.9 ol sheedy qokedy |  
| **key chey key** 󿐢󿐆󿐗 󿐌󿐏󿐆󿐗 󿐢󿐆󿐗 | 28 | 15.2 | 16.0 | 26 | f41r.7 qokedy chedy qokedy; f76r.41 okedy lcheey qokey; f76v.20 qokeedy cheedy qokeedy; f77v.36 qokedy lchedy qokedy |  
| **shey kain shey** 󿐊󿐏󿐆󿐗 󿐢󿐐󿐀󿐁 󿐊󿐏󿐆󿐗 | 12 | 5.4 | 2.8 | 7 | f75r.40 shedy qokain shedy; f75v.41 shedy qokain shey; f76v.39 lshedy qokaiin shedy; f79r.16 sheey qokain shey |  
| **chey key chey** 󿐌󿐏󿐆󿐗 󿐢󿐆󿐗 󿐌󿐏󿐆󿐗 | 16 | 9.9 | 7.8 | 14 | f75r.29 olchey qokeedy chedy; f76r.20 lchedy qokey qolchey; f76r.25 chey qokeey lchedy; f76v.22 lchey qokedy chedy |  
| **dain chey key** 󿐉󿐐󿐀󿐁 󿐌󿐏󿐆󿐗 󿐢󿐆󿐗 | 12 | 6.9 | 2.6 | 8 | f39r.14 daiin chedy ykeey; f46v.5 daiin chedy okeedy; f75r.29 dain olchey qokeedy; f82r.23 daiin chey qokeeedy |  
| **kar shey kain** 󿐢󿐐󿐃 󿐊󿐏󿐆󿐗 󿐢󿐐󿐀󿐁 | 6 | 2.8 | 0.8 | 2 | f76r.29 qokar shedy qokain; f80v.27 olkar shey qokain; f82v.28 qokar shey qokain; f83v.12 olkar sheedy qokain |  
| **chey key key** 󿐌󿐏󿐆󿐗 󿐢󿐆󿐗 󿐢󿐆󿐗 | 41 | 31.9 | 16.9 | 27 | f1r.26 chey keey keey; f56r.3 chey keey qokeey; f76r.8 chey lkeedy okey; f76r.19 qolchey qokeey qokeey |  
| **shey kain chey** 󿐊󿐏󿐆󿐗 󿐢󿐐󿐀󿐁 󿐌󿐏󿐆󿐗 | 11 | 7.2 | 2.8 | 7 | f75r.22 shey qokain chedy; f75v.49 shey okain chedy; f79r.18 olshey qokaiin chey; f80v.12 shey qokain chedy |  
| **chey key tey** 󿐌󿐏󿐆󿐗 󿐢󿐆󿐗 󿐣󿐆󿐗 | 13 | 9.1 | 4.6 | 12 | f72v2.1 cheey okeey teey; f79v.24 chedy qokeey oteey; f81r.15 cheedy qokeedy otedy; f82r.13 olchedy qokeedy qotedy |  
| **s ain chey** 󿐊 󿐐󿐀󿐁 󿐌󿐏󿐆󿐗 | 6 | 3.6 | 0.4 | 2 | f82r.16 s aiin chey; f89r2.25 s aiin qocheey; f103r.14 s aiin chey; f104r.2 s aiin chey |  
| **shey key kain** 󿐊󿐏󿐆󿐗 󿐢󿐆󿐗 󿐢󿐐󿐀󿐁 | 11 | 7.6 | 3.4 | 8 | f76r.17 shedy qokeedy okain; f77v.16 shedy qokedy qokain; f77v.38 shedy qokedy qokain; f79v.38 shedy qokeey okain |  
| **kain chey kain** 󿐢󿐐󿐀󿐁 󿐌󿐏󿐆󿐗 󿐢󿐐󿐀󿐁 | 11 | 7.6 | 4.2 | 10 | f75v.5 kain olchey qokain; f77r.35 okaiin chedy qokain; f79r.18 qokaiin chey qokain; f80r.46 qokain cheey olkain |  
| **tey key key** 󿐣󿐆󿐗 󿐢󿐆󿐗 󿐢󿐆󿐗 | 21 | 16.3 | 10.5 | 18 | f26r.8 ytedy qokeedy qokedy; f76r.5 otey qokedy lkedy; f77r.42 qotedy qokeedy qokeedy; f78r.7 otedy qokedy qokedy |  
| **chey kain chey** 󿐌󿐏󿐆󿐗 󿐢󿐐󿐀󿐁 󿐌󿐏󿐆󿐗 | 12 | 8.9 | 4.9 | 9 | f76v.32 chedy qokaiin chedy; f76v.40 chey qokaiin cheedy; f79r.7 cheey qokain chey; f79v.6 chedy qokain chedy |  
| **shey key chey** 󿐊󿐏󿐆󿐗 󿐢󿐆󿐗 󿐌󿐏󿐆󿐗 | 11 | 8.2 | 4.2 | 10 | f51v.11 sheey ykeey chey; f76r.23 sheedy qokedy chedy; f76r.26 shey qokey qolchedy; f76v.20 lshedy qokeedy cheedy |  
| **shey key tey** 󿐊󿐏󿐆󿐗 󿐢󿐆󿐗 󿐣󿐆󿐗 | 10 | 7.6 | 3.3 | 8 | f76v.13 sheedy okeeedy qoteedy; f77r.14 shedy qokeedy qotedy; f77r.27 shedy qokeedy qotedy; f79v.8 sheedy qokeey qoteedy |  
| **key key key** 󿐢󿐆󿐗 󿐢󿐆󿐗 󿐢󿐆󿐗 | 67 | 60.1 | 39.2 | 57 | f31r.10 okedy okedy qokedy; f31r.10 okedy qokedy qokeedy; f41r.10 ykedy qokeedy qokedy; f75r.13 keedy qokedy qokedy |  
| **key key ky** 󿐢󿐆󿐗 󿐢󿐆󿐗 󿐢󿐗 | 8 | 6.1 | 2.9 | 7 | f81v.11 qokeey okeey oky; f82v.18 olkeedy qokeedy oky; f83r.30 okeedy qokeedy qoky; f84r.31 olkedy qokedy qoky |  
| **kain shey key** 󿐢󿐐󿐀󿐁 󿐊󿐏󿐆󿐗 󿐢󿐆󿐗 | 11 | 10.0 | 3.5 | 10 | f76r.17 lkain shedy qokeedy; f76v.39 qokaiin shedy okedy; f77r.14 qokaiin shedy qokeedy; f77r.27 okaiin shedy qokeedy |  
| **chey qol chey** 󿐌󿐏󿐆󿐗 󿐝󿐔󿐚 󿐌󿐏󿐆󿐗 | 6 | 5.4 | 1.0 | 3 | f75v.44 chedy qol chedy; f79r.6 olcheey qol chey; f81v.25 chey qol chedy; f82r.21 chey qol chedy |  
| **chey kain shey** 󿐌󿐏󿐆󿐗 󿐢󿐐󿐀󿐁 󿐊󿐏󿐆󿐗 | 7 | 6.7 | 2.9 | 6 | f77r.16 chedy qokaiin shedy; f77r.35 chedy qokain sheedy; f80r.29 chedy qokain shedy; f80r.46 cheey olkain shedy |  
| **key key kain** 󿐢󿐆󿐗 󿐢󿐆󿐗 󿐢󿐐󿐀󿐁 | 17 | 17.2 | 6.7 | 14 | f50v.3 ykeeey qokedy okain; f75r.13 qokedy qokedy qokain; f76r.16 qokeey okeey kain; f79v.7 kedy qokeedy qokain |  
| **shey key key** 󿐊󿐏󿐆󿐗 󿐢󿐆󿐗 󿐢󿐆󿐗 | 23 | 26.5 | 10.1 | 19 | f75r.39 yshedy qokeedy qokeedy; f75v.47 shedy qokedy qokeedy; f76r.3 yshey qokeey qokey; f76v.8 sheedy qokeedy okeedy |  

傷寒論: 湯主之 132 (129), 太陽病 61 (22), 取三升 53 (10), 承氣湯 53 (13), 服一升 52 (17), 草二兩 51 (18), 溫服一 49 (32), 桂枝湯 48 (48), 甘草二 48 (50), 少陰病 45 (21), 煮取三 41 (39), 日三服 39 (6), 陽明病 39 (36), 小便不 34 (20), 便不利 33 (3), 大棗十 33 (31), 十二枚 32 (5), 棗十二 31 (10), 以水一 31 (21), 柴胡湯 31 (31), 薑三兩 29 (10), 可發汗 27 (12), 大承氣 27 (27), 取一升 26 (8), 脈浮而 26 (20), 煮取一 26 (21), 汗出而 25 (21), 上四味 24 (3), 六七日 24 (6), 四逆湯 24 (16)  
