"""Characters the Mac's Cantonese voice (Sinji) reads as a syllable when they stand alone.

Made by tools/make_homophones.py; don't edit by hand. The first character of each entry is the one
to say instead of another: it has no second reading whenever there is such a character.
"""

_TABLE = """
aa1:丫鴉鸦 aa2:啞哑 aa3:氬亞阿呀啊 aai1:埃挨唉 aai3:隘 aak1:軛 aak2:額 aan3:晏 aang1:罌 aap3:鴨 aat3:壓压遏押 ai1:哎 ai2:矮
ai3:縊 ak1:厄扼呃握 am1:庵菴諳鵪 am2:黯 am3:暗 ang1:鶯 au1:甌鷗歐 au2:毆嘔 baa1:笆芭爸葩巴疤叭 baa2:靶把 baa3:壩灞霸 baa6:罷吧
baai2:擺襬摆 baai3:拜湃 baai6:敗败 baak3:佰百伯 baak6:帛菔白匐 baan1:斑班瘢頒颁 baan2:板版舨鈑闆阪扳 baan6:辦办扮 baang1:繃
baat3:捌八 baau1:苞包胞鮑 baau2:飽饱 baau3:爆 bai1:跛 bai3:蔽閉闭 bai6:幣弊敝斃陛薜 bak1:北 bam1:泵 ban1:彬豳奔檳濱繽賓賁 ban2:品稟
ban3:殯鬢儐臏嬪 ban6:笨 bang1:崩蹦 bat1:畢筆蹕毕笔不甭 bat6:弼拔跋鈸 be1:啤 bei1:卑悲碑裨詖陂 bei2:妣沘俾彼畀媲比 bei3:庇臂轡痺祕秘鉍匕泌
bei6:避備憊鼻备箄被篦 beng2:鉼餅 beng3:柄 beng6:病 bik1:碧襞愎璧壁迫逼 bin1:辮鞭邊边砭 bin2:匾貶贬扁褊 bin3:變变 bin6:卞汴辨辯釆弁便
bing1:兵乒冰 bing2:丙炳秉摒 bing3:迸 bing6:並併并 bit1:必嗶 bit3:鱉 bit6:別癟别彆 biu1:彪標膘鏢鑣标錶表杓 biu2:婊裱 bo1:波玻菠坡
bo3:播鄱簸 bok1:扑 bok3:博膊駁亳搏縛缚 bok6:箔鉑雹薄 bong1:幫梆邦帮 bong2:綁绑鎊榜 bong6:磅 bou1:褒鈽誧 bou2:保葆補褓补堡簿寶宝
bou3:佈怖布報报埔 bou6:捕部哺步曝暴 bui1:杯盃 bui3:揹狽貝鋇輩邶背 bui6:悖焙 buk1:卜 buk6:僕濮瀑蹼仆 bun1:搬般 bun2:本畚苯 bun3:半姅
bun6:叛畔絆拌胖伴 but3:缽 but6:勃渤脖荸孛撥 caa1:叉差 caa3:詫诧岔 caa4:搽茶查 caai1:猜釵 caai2:踩 caai4:豺儕柴 caak3:冊坼拆策册
caak6:賊 caam1:攙縿參摻参 caam2:慘惨 caam3:懺杉讖儳 caam4:慚毚讒饞巉蠶 caan1:餐 caan2:剷產鏟产 caan3:燦璨灿羼 caan4:殘残 caang2:橙
caang3:撑撐 caap3:插 caat3:察獺刷擦 caau1:抄鈔 caau2:吵炒 caau4:巢 cai1:悽淒萋妻棲 cai3:砌 cai4:齊齐 cai5:薺 cak1:惻測
cam1:侵 cam2:寢 cam4:尋潯寻沉 cam5:蕈 can1:瞋親亲嗔 can2:疹診疢 can3:櫬襯趁衬 can4:塵尘陳陈 cang4:層 cap1:緝輯戢 cat1:七柒漆
cau1:秋鞦鰍抽 cau2:丑醜瞅 cau3:湊溴臭輳嗅揍 cau4:儔囚惆疇稠躊泅籌綢裯酬 ce1:奢車车 ce2:扯且 ce3:斜 ce4:邪 cek3:呎赤尺 ceoi1:催吹崔摧炊璀趨趋蛆
ceoi2:取娶 ceoi3:翠脆橇趣 ceoi4:捶隨随徐槌鎚隋錘箠除 ceon1:春鶉皴 ceon2:蠢 ceon4:巡循旬秦 ceot1:齣出絀 ci1:嗤痴癡笞蚩雌疵魑
ci2:侈始恥此褫豕齒矢柿 ci3:啻幟熾翅賜廁次刺 ci4:墀慈瓷磁臍詞踟辭馳词辞弛持池祠茨泜遲迟 ci5:似姒恃 cik1:慼敕斥叱戚飭螫槭 cim1:殲簽籤纖签 cim2:諂 cim3:塹暹僭
cim4:潛 cin1:仟千遷阡韆 cin2:淺浅濺 cin4:前纏缠钱錢 cin5:踐践 cing1:清蜻青菁稱鯖称 cing2:拯逞郢请請 cing3:秤 cing4:呈懲情晴澄程 cip3:妾
cit3:徹撤澈設轍设切 ciu1:超昭釗鍬橾 ciu2:愀悄 ciu3:俏峭肖誚 ciu4:憔樵潮瞧晁朝譙 co1:初磋芻蹉雛嵯搓 co2:楚礎 co3:挫銼錯错 co4:鋤 co5:坐
coek3:綽芍桌灼勺鵲卓戳噱 coeng1:娼昌猖窗鏘鯧倡嗆槍鎗倀 coeng2:腸搶 coeng3:唱暢畅悵怅 coeng4:庠戕檣牆祥翔萇墙場薔詳场蔷 coi2:彩採睬綵采 coi3:菜蔡賽
coi4:材裁才纔財 cong1:滄瘡艙沧疮倉蒼苍傖 cong2:廠敞氅闖闯 cong3:創愴创 cong4:床藏 cou1:粗操 cou2:草 cou3:厝噪措燥糙譟躁澡醋 cou4:嘈曹槽漕
cuk1:促歜矗蓄速齪束畜簇簌蹙蹴 cung1:充匆沖聰蔥樅衝衷冲憧 cung2:冢塚寵宠 cung4:叢丛蟲松虫從从 cyu2:杵楮褚處处 cyu4:櫥躇廚 cyu5:杼柱佇曙苧貯儲署储
cyun1:川村穿釧 cyun2:喘忖舛揣 cyun3:爨吋寸竄串 cyun4:佺存泉痊荃詮銓全傳传 cyut3:猝撮茁咄 daa2:打 daai2:歹 daai3:戴帶带 daai6:大
daam1:擔担耽 daam2:膽 daam6:啖啗氮澹淡 daan1:丹簞單单 daan2:蛋彈弹 daan3:誕诞旦訑 daan6:但憚 daap3:答褡瘩搭 daap6:遝踏疊 daat3:靼怛
daat6:達达 dai1:低氐胝 dai2:柢牴詆邸抵底砥 dai3:帝諦 dai6:棣第逮悌遞隸弟 dak1:德得 dak6:特 dan2:躉 dan6:燉 dang1:燈登灯蹬 dang2:等
dang3:嶝磴凳 dang6:鄧瞪 dat6:凸突 dau1:兜 dau2:蚪陡斗豆 dau6:脰逗痘竇 de1:爹 dei6:哋地 dek6:笛 deng1:釘 deoi1:堆 deoi2:隊
deoi3:碓對对兌 deon1:惇噸墩蹲敦 deon6:遁鈍盹沌頓顿 di1:啲 dik1:嫡的鏑嘀 dik6:敵滌荻迪敌滴狄逖 dim2:點点 dim3:店惦玷 din1:巔癲顛巅癫碘
din2:典 din6:奠殿澱電靛淀电佃鈿甸 ding1:仃盯叮汀丁 ding2:鼎酊頂 ding3:錠訂 ding6:定 dip2:碟 dip6:牒諜蝶喋褶 dit3:跌 dit6:秩絰耋迭
diu1:凋刁叼碉貂鯛丟彫雕 diu3:釣弔吊 diu6:掉 do1:多 do2:跺躲朵 do6:惰馱墮堕 doek3:琢涿剁啄 doi2:袋 doi6:代岱玳黛待迨 dok6:踱鐸
dong1:儅噹襠當当鐺 dong2:讜擋黨党挡檔 dong6:蕩盪荡 dou1:刀都叨嘟 dou2:島搗睹賭岛倒堵 dou3:蠹到 dou6:導悼杜盜稻鍍导渡蹈妒燾度道 duk1:督篤
duk6:櫝犢獨髑黷独瀆牘讀毒 dung1:咚冬東鼕东 dung2:懂董 dung3:凍冻 dung6:動慟胴动恫棟峒洞湩 dyun1:端耑 dyun2:短 dyun3:鍛锻 dyun6:段緞断斷
dyut6:奪 faa1:花 faa3:化 faai3:塊傀筷快 faan1:幡繙翻返番 faan2:反瓣 faan3:販 faan4:凡墦煩藩釩烦帆樊礬梵繁蕃 faan6:範范犯氾汎飯饭泛
faat3:琺砝髮法發发 fai1:徽揮暉輝麾挥辉 fai3:廢废沸肺芾費 fai6:吠痱 fan1:勛勳吩婚棻氛燻紛芬葷醺勋昐昏薰壎分 fan2:粉 fan3:糞訓训 fan4:墳汾焚坟
fan5:憤奮奋 fan6:份忿 fat1:彿忽惚氟紱紼囫拂窟弗 fat6:乏伐筏罰閥罚怫佛 fau2:缶剖否 fau4:涪芣浮裒 fau6:阜埠 fe1:啡 fei1:扉霏飛飞妃非菲
fei2:誹匪屝斐翡 fei4:腓肥 fo1:科蝌稞髁窠 fo2:伙夥火顆颗 fo3:課课貨货 fok3:霍攫 fong1:方枋肓肪芳荒慌謊坊 fong2:倣幌恍晃紡舫訪仿彷房 fong3:放況
fong4:妨防 fu1:伕俘呼孚孵敷枯膚趺骷麩肤鈇夫 fu2:俯府撫斧琥釜抚楛腑虎頫莆唬苦甫 fu3:富褲賦咐庫副 fu4:符芙乎扶 fu5:婦 fu6:付腐訃負賻赴輔附駙负父傅
fui1:恢詼魁奎灰虺 fui2:洧鮪 fui3:悔晦誨喙 fuk1:幅腹蝠輻福馥覆 fuk6:服袱伏復复 fun1:寬歡髖宽欢 fun2:梡款 fung1:丰封峰楓烽瘋蜂豐鋒疯風风 fung2:俸
fung3:諷 fung4:逢縫馮缝 fung6:奉鳳 fut3:闊阔蛞 ga4:嘎 gaa1:傢嘉葭袈豭伽加痂迦噶家 gaa2:假賈 gaa3:價嫁稼咖駕价架 gaai1:佳皆街階阶 gaai2:解
gaai3:尬屆戒界疥芥誡介 gaak3:膈格鎘隔革鬲 gaam1:監緘 gaam2:減减 gaam3:鑑鑒尷淦橄 gaan1:奸姦艱菅艰間间 gaan2:揀柬筧鹼拣簡繭简 gaan3:諫澗
gaang1:耕 gaap3:胛鉀甲莢頰浹蛤鴿夾夹 gaat3:戛 gaau1:膠蛟郊交跤鮫 gaau2:搞狡餃攪皎搅絞 gaau3:窖教較较鉸 gai1:雞 gai3:繼薊继髻計计
gam1:今甘疳金柑 gam2:感敢錦锦 gam3:贛禁咁 gam6:撳 gan1:巾根觔跟斤筋 gan2:緊謹紧僅瑾饉仅 gan3:艮 gan6:近覲 gang1:庚粳羹賡 gang2:亙埂耿梗哽
gang3:更 gap1:急 gap3:郃 gat1:吉桔 gau1:鳩 gau2:久狗玖韭九苟枸赳纠糾 gau3:廄救灸疚雊咎垢夠究詬遘够 gau6:舊旧柩 ge3:嘅
gei1:乩姬機璣磯箕羈肌譏飢饑羁基畿机嘰犄 gei2:幾杞紀麂纪几己 gei3:寄既記记覬洎 gei6:妓技芰忌 geng2:頸颈 geng3:鏡镜 geoi1:居 geoi2:矩舉莒齲举
geoi3:倨屨據踞据鋸句 geoi6:具巨炬苣鉅颶懼遽惧 gik1:擊激击亟戟棘 gik6:極极 gim1:兼縑 gim2:撿檢瞼 gim3:劍 gim6:儉 gin1:堅肩坚 gin3:建見见毽腱
gin6:健鍵件 ging1:兢荊京涇經经驚惊矜 ging2:境憬璟竟警景 ging3:敬徑逕径莖 ging6:競竞痙勁 gip3:劫澀 git3:潔拮結结 git6:傑杰桀 giu1:嬌驕
giu2:繳矯僥侥 giu3:叫 giu6:撬 go1:歌哥 go3:箇個个 goek3:腳脚 goeng1:僵姜疆羌薑韁 goeng6:彊 goi1:垓該賅该 goi2:改 goi3:蓋盖
gok3:各擱玨閣角鉻閤覺觉 gon1:竿肝乾杆桿 gon2:稈趕赶 gon3:幹榦干 gong1:剛岡崗江綱缸肛刚扛釭 gong2:港講讲 gong3:絳鋼降槓杠 got3:割葛
gou1:皋篙糕羔高膏睪 gou2:杲槁稿縞鎬 gou3:誥告 gu1:姑孤菰蛄辜鴣鈷咕沽 gu2:牯瞽股蠱鼓估罟古 gu3:僱錮雇顧顾固故 guk1:掬菊鞠鵠穀轂谷 guk2:局 guk6:侷跼
gun1:倌官棺觀观冠 gun2:琯管館莞 gun3:灌罐鸛貫贯盥 gung1:功宮工弓恭攻蚣躬龔供公 gung2:拱鞏 gung3:貢 gung6:共 gwaa1:瓜呱 gwaa2:寡
gwaa3:卦挂掛 gwaai1:乖 gwaai2:拐枴 gwaai3:怪 gwaak3:摑 gwaan1:關鰥关 gwaan3:慣惯 gwaat3:颳刮 gwai1:圭皈閨珪歸鮭归龜
gwai2:晷詭軌鬼轨 gwai3:季桂癸貴贵悸瑰 gwai6:匱簣跪餽櫃柜 gwan1:君軍军鈞筠焜均 gwan2:滾滚袞輥鯀 gwan3:棍 gwan6:郡 gwang1:肱薨轟 gwat1:骨橘
gwat6:崛倔掘 gwik1:洫 gwing2:炯迥 gwo1:戈 gwo2:猓裹果 gwo3:過过 gwok3:幗槨蟈國郭国 gwong1:洸胱光 gwong2:廣獷誑广 gyun1:娟捐涓鵑狷
gyun2:捲卷 gyun3:眷絹券 gyun6:倦 gyut3:劂 haa1:蝦哈 haa2:吓 haa4:瑕遐霞暇 haa6:夏廈煆下 haai1:揩嗨 haai4:諧孩鞋骸偕 haai5:蟹邂駭
haai6:械懈 haak1:赫 haak3:嚇客喀 haam2:餡 haam3:喊 haam4:函涵啣銜鹹咸 haam5:檻 haan4:嫻閑閒闲 haan5:僩 haan6:限 haang1:坑阬
haap3:呷 haap6:狎峽峡匣柙狹 haau1:哮敲嘐拷烤酵鄗吼 haau2:考巧 haau3:孝 haau4:姣 haau6:傚效校詨 hai4:兮奚蹊 hai6:繫係系 hak1:克刻剋黑
ham1:堪蚶坩戡 ham2:砍坎 ham3:崁勘瞰嵌 ham4:酣含 ham5:頷 ham6:憾撼陷 han2:墾很懇狠 han4:痕 han6:恨 hang1:鏗亨哼 hang2:肯啃
hang4:衡恆行 hang6:倖幸杏悻 hap1:恰洽 hap6:盍闔俠溘瞌頜盒磕合 hat1:乞迄 hat6:劾檄瞎翮轄核 hau2:口 hau4:猴篌侯喉 hau5:厚 hau6:堠逅鱟后後候
hei1:僖希晞曦欺烯熙熹犧稀羲譆牺唏嘻嘿嬉禧 hei2:起喜豈 hei3:器憩汽棄弃氣气戲戏 hek3:吃喫 heng1:輕轻 heoi1:墟虛虚訏噓嘘 heoi2:栩許许煦 heoi3:去
him1:謙谦 him2:險险 him3:欠 hin1:愆牽祆軒騫牵掀搴縴纤 hin2:蜆譴遣顯显衍 hin3:憲獻献 hing1:卿氫馨兄興兴 hing3:磬罄慶庆 hip3:怯協歉脅协
hip6:勰愜挾 hit3:歇 hiu1:梟驍囂澆 hiu2:曉晓 hiu3:竅 ho1:訶苛坷呵 ho2:可 ho4:河蚵何荷 ho6:賀贺 hoe1:靴 hoeng1:香鄉乡
hoeng2:享晌響餉饗响饷 hoeng3:向嚮 hoi1:開开 hoi2:愷海剴凱 hoi6:亥氦害 hok2:鶴 hok3:殼壳 hok6:學学 hon2:罕侃刊捍 hon3:漢看
hon4:寒韓鼾 hon5:旱悍 hon6:瀚翰汗銲焊 hong1:劻匡康腔筐糠 hong2:巷慷 hong3:炕 hong4:杭航吭沆 hong6:項 hot3:喝暍渴褐曷 hou1:蒿
hou2:好 hou3:犒耗 hou4:嗥嚎壕濠蠔豪毫 hou6:昊浩顥皓號号 huk1:哭 huk6:酷斛 hung1:兇凶匈崆洶硿胸汹空倥 hung2:孔恐 hung3:控汞哄烘
hung4:洪熊雄鴻鸿虹黌紅红 hung6:訌鬨 hyun1:喧暄萱圈諼晅煖 hyun2:犬畎 hyun3:勸劝絢 hyut3:血 jaa5:也 jaa6:廿 jaai2:踹 jam1:嶔欽音陰阴
jam2:飲饮 jam3:蔭荫 jam4:淫霪壬妊吟 jam5:荏 jam6:賃任衽飪 jan1:因姻恩慇昕欣氤茵甄殷訢 jan2:忍隱隐 jan3:釁印 jan4:夤寅人仁 jan5:引蚓癮縯
jan6:仞刃孕胤軔紉韌 jap1:揖泣翕邑浥 jap6:入 jat1:一壹 jat6:佾溢鎰佚軼逸日 jau1:丘幽憂蚯邱忧優优咻休 jau2:黝鈾柚 jau3:幼
jau4:尤悠攸柔猶猷疣郵鞣犹揉油游蹂遊酋魷鯈由 jau5:牖莠誘酉友有 jau6:佑侑又宥祐右囿釉鼬 je4:耶椰爺琊 je5:冶惹野 je6:偌夜廾 jeng4:贏 jeoi5:蕊
jeoi6:睿裔銳 jeon6:閏潤 ji1:伊醫姨漪衣咿噫依 ji2:偯旖綺倚椅咦 ji3:懿意 ji4:儀圯夷彝怡栘疑痍移胰貽頤仪宜誼飴谊沂迆迤兒而儿 ji5:以已爾矣耳邇擬議洱
ji6:劓異貳二易義异 jik1:億憶抑益臆忆 jik6:亦奕帟弈弋役疫繹翌蜴驛液翼腋譯掖逆 jim1:淹奄 jim2:掩魘 jim3:饜俺厭厌 jim4:嫌炎閻嚴髯严鹽簷檐 jim5:儼染苒冉
jim6:艷豔釅驗艳焰燄 jin1:嫣胭湮煙菸嚥焉咽烟 jin2:堰郾鼴偃演 jin3:宴燕 jin4:妍延涎燃筵舷言賢弦然絃研 jin5:兗 jin6:峴彥莧諺唁現硯现
jing1:嚶嬰櫻瑛瓔纓膺英鷹鸚樱 jing2:影映 jing3:應应 jing4:仍刑型塋嬴形楹瀛熒營硎縈螢邢凝瑩盈蠅迎陘 jing6:認认 jip3:靨醃腌 jip6:曄業鄴业孽葉頁叶
jit3:噎 jit6:熱热臬 jiu1:吆腰邀夭 jiu2:妖擾繞绕 jiu3:要 jiu4:堯姚榣窯謠遙饒谣遥搖瑤摇蟯嬈洮橈 jiu5:舀 jiu6:曜耀鷂 jo1:喲唷 joek3:約约躍跃
joek6:弱瘧篛籥虐鑰鶸曰若藥药 joeng1:殃秧鴦泱央鞅 joeng2:怏 joeng4:佯徉暘瘍禳鍚颺揚楊洋煬陽阳烊羊 joeng5:氧癢養养痒仰 joeng6:恙漾讓让嚷壤樣釀攘样
juk1:勗旭昱沃頊毓煜郁燠 juk6:堉慾欲浴獄辱狱玉肉褥育 jung1:嗡翁邕雍壅 jung2:蓊俑冗恿擁湧甬絨臃蛹踴拥涌 jung4:容庸慵戎榕溶熔融鄘鎔蓉傭茸佣 jung5:勇 jung6:用
jyu1:紆迂于於 jyu2:嫗魚鱼瘀淤 jyu4:儒嚅如妤娛愚榆歟渝漁濡瑜腴萸虞蝓褕諛輿餘娱余禺臾茹蠕覦隅雩孺竽俞盂圩嶼 jyu5:乳圄圉宇敔汝禹羽齬語雨语予庾與与
jyu6:喻寓澦癒禦裕諭遇預馭预愈瘉籲譽豫誉峪逾御愉吁 jyun1:冤淵蜿鳶鴛 jyun2:苑丸婉阮院宛 jyun3:怨 jyun4:元完懸汍沿源猿玄袁轅鉛騵悬園圓沅湲緣园圆缘炫爰原眩員
jyun5:軟鉉软遠远 jyun6:愿願縣 jyut6:刖悅玥穴粵越軏閱月乙 kaa1:卡 kaai2:楷 kaak1:緙 kaau3:靠銬 kai1:溪嵇稽谿 kai2:啟 kai3:愒契
kam1:襟噤 kam4:噙禽擒琴 kan4:勤芹 kap1:吸汲級給级给伋岌 kap6:及 kat1:咳 kau1:溝沟媾 kau3:叩寇釦扣搆構購构 kau4:梂毬求球裘 kau5:臼舅
ke2:茄 ke4:瘸騎骑 kei1:崎畸 kei3:冀暨驥 kei4:岐歧淇琪祁祈祺錡鰭麒旗期棋琦祇俟其圻奇耆 kei5:企 kek6:劇剧屐 keoi1:嶇拘軀駒驅躯驱佝俱區区
keoi4:劬璩衢渠瞿 keoi5:拒距佢 kim4:箝鈐黔鉗 kin4:虔 king1:傾 king2:頃 king4:檠瓊鯨擎 kit3:碣竭鍥孑挈擷羯蠍頡謁訐詰黠揭 kiu2:橋桥轎
kiu4:僑喬翹 kiu5:蹺 koek3:卻却 koeng4:強强 koeng5:繈 koi3:鈣丐愾慨溉概 kok3:壑恪確榷涸郝确 kong3:伉抗亢 kui2:劊檜潰膾賄溃儈繪绘
kuk1:蛐曲麴 kung4:窮穷穹 kut3:聒括豁 kwaa1:垮夸誇跨 kwaa2:褂 kwaa3:胯 kwaang1:眶框 kwaang3:逛 kwai1:盔窺虧規窥规
kwai4:夔攜畦逵携揆睽葵 kwan1:坤髡崑昆琨錕 kwan2:捆梱綑菌 kwan3:窘睏困 kwan4:群裙 kwik1:隙 kwok3:廓 kwong3:壙曠旷礦擴 kwong4:狂
kyun4:權蜷踡权拳 kyut3:厥孓抉獗缺蕨觼訣闋決譎蹶闕决鱖鴃 laa1:啦 laa3:喇 laai1:拉 laai3:癩 laai6:籟瀨賴赖 laak1:肋 laam2:攬
laam4:婪襤嵐籃藍 laam5:覽览欖濫 laam6:艦纜 laan4:攔籣闌拦斕瀾蘭欄難难 laan5:懶懒 laan6:爛烂 laang5:冷 laap6:蠟臘垃邋立吶 laat6:剌辣
laau4:捞撈 lai4:犁黎 lai5:澧禮醴礼蠡 lai6:例儷勵欐礪荔蠣励癘麗丽厲捩 lak6:勒 lam1:冧 lam4:琳林霖臨临淋 lam5:凜懍 lat1:甩 lau1:褸褛
lau2:瘤樓楼摟 lau4:瀏琉硫螻劉婁榴流留髏遛嘍 lau5:柳簍 lau6:瘺陋霤漏鏤餾溜 lei1:璃喱 lei2:梨 lei4:漓罹驪狸琍籬貍釐離犛瀰离彌 lei5:俚娌鋰鯉履李浬邐理里哩
lei6:俐吏痢莉蒞蜊利 lek1:叻 lek6:壢 leng3:靓 leng5:嶺 leoi4:嫘縲羸雷擂蕾鐳騾 leoi5:侶儡呂屢磊鋁侣旅膂閭裡櫚縷壘垒餒漯女 leoi6:濾淚類泪类唳慮虑耒戾累
leon2:卵 leon4:崙掄淪燐璘鄰鱗沦侖倫綸轔遴麟磷輪 leon6:吝藺躪論论 leot6:慄溧律栗聿 lik1:礫溺 lik6:曆酈力歷历靂瀝 lim4:奩濂鐮帘廉簾 lim5:斂臉脸
lim6:瀲殮 lin2:鏈 lin4:憐漣鰱蓮連怜连 lin5:攆輦 lin6:楝煉練练鍊 ling2:擰 ling4:凌昤櫺泠綾羚翎聆菱蔆蛉陵鴒伶玲苓齡鈴稜靈灵檸零 ling5:領领
ling6:另楞愣令 lip6:獵鬣 lit3:裂 lit6:冽洌烈列 liu4:嘹聊遼寮療疗僚寥燎繚 liu5:瞭暸了 liu6:廖料 lo1:囉 lo2:裸螺 lo4:儸蘿玀邏鑼籮羅
loek6:掠略 loeng2:輛 loeng4:粱糧良梁樑涼 loeng5:倆魎兩两 loeng6:亮諒谅量 loi4:萊徠來来 loi6:睞 lok3:烙珞雒犖胳 lok6:洛駱絡酪落
long4:榔廊琅瑯郎狼螂 long5:朗 long6:晾浪 lou1:嚕 lou2:佬 lou4:廬瀘癆臚鑪顱鱸嘮爐牢炉勞盧蘆驢 lou5:擄櫓滷虜魯鹵姥老潦 lou6:賂鷺露路 luk1:碌麓
luk2:鹿 luk6:僇戮氯祿穋陸綠錄录绿六 lung1:窿 lung4:嚨朧瓏矓咙聾隆龍龙籠 lung5:壟隴攏 lung6:弄 lyun1:攣 lyun2:戀恋 lyun4:巒灤鑾鸞聯孿
lyun6:亂乱 lyut3:劣 maa1:嬤媽妈 maa3:嘛嗎吗 maa4:痲痳麻 maa5:瑪碼馬码马螞蚂 maa6:罵 maai4:埋霾 maai5:買买 maai6:邁賣卖 maak3:擘
maan4:蠻 maan5:晚 maan6:幔縵慢漫萬蔓鏝饅鰻曼万 maang4:盲 maang5:錳猛艋蜢 maang6:孟 maau1:貓猫 maau4:矛茅錨 maau5:泖鉚牡卯茆
maau6:貌 mai4:迷謎瞇 mai5:弭敉米 mai6:袂咪 mak6:默脈貊陌驀蓦墨麥 man1:蚊 man4:岷民玟雯紋聞纹文氓 man5:刎吻愍憫敏泯閔湣閩抆抿澠紊 man6:問问汶
mang4:甍萌盟 mat1:乜 mat6:勿密蜜謐物襪 mau1:痞 mau4:牟眸謀 mau5:某畝 mau6:懋茂謬貿 me1:咩羋 mei1:屘 mei2:味 mei4:楣湄眉糜薇麋黴微
mei5:娓美鎂尾靡 mei6:寐未媚魅 meng2:名 mik6:冪汨糸覓觅 min4:眠綿绵棉 min5:冕勉沔湎緬缅偭免娩靦 min6:麵面 ming4:螟鳴鸣明 ming5:冥皿酩茗暝銘铭瞑
ming6:命 mit6:滅篾蔑灭 miu2:廟 miu4:描瞄苗 miu5:杪渺眇緲杳秒窈邈藐 miu6:妙繆 mo1:魔摩麼么 mo2:摸 mo4:蘑磨 mok1:剝 mok2:膜
mok6:寞幕漠莫 mon1:芒 mong4:忙杗茫忘虻亡 mong5:惘罔蟒輞魍妄網莽 mong6:望 mou1:蟆 mou2:帽 mou4:巫毋糢蕪誣謨摹模毛髦嫵無无 mou5:侮姆憮拇武舞鵡母
mou6:務募墓戊暮耄霧騖务雾骛冒慕瑁 mui4:煤玫媒枚莓梅霉 mui5:每 mui6:昧沬妹 muk6:沐牧目睦穆苜木 mun4:們瞞们捫門门蹣 mun5:滿满 mun6:悶闷懣燜 mung1:檬
mung2:懵 mung4:朦濛矇蒙 mung6:夢梦 mut3:抹 mut6:歿茉沒沫没末 naa4:娜 naa5:哪那 naai5:氖迺乃 naam4:喃楠男南 naan5:赧 naap6:納鈉訥
naat6:捺 naau4:呶鐃撓 naau6:鬧 nai4:泥 nan2:撚 nang4:能 nap1:粒凹 nau2:妞扭紐鈕朽忸 nau6:耨 ne1:呢 nei4:妮怩尼 nei5:你您旎妳
nei6:餌膩 ng4:吳蜈鼯吾梧唔 ng5:五伍午 ng6:寤誤晤悟嗯 ngaa4:蚜衙芽牙 ngaa5:雅瓦 ngaa6:訝讶 ngaai4:崖捱涯 ngaai6:艾刈 ngaak1:渥
ngaak6:詻 ngaam4:癌岩巖 ngaan4:顏 ngaan5:眼 ngaan6:贗雁 ngaang6:硬 ngaau4:崤淆爻肴餚 ngaau5:咬 ngai3:翳 ngai4:巍霓危倪桅
ngai5:蟻蚁 ngai6:偽毅睨羿藝詣艺魏 ngak1:齷 ngan4:垠鄞齦銀 ngat6:兀屹訖疙 ngau1:勾鉤 ngau4:牛 ngau5:偶耦藕 ngit6:齧 ngo4:俄娥峨訛鵝蛾
ngo5:我 ngo6:臥餓 ngoi2:藹曖皚 ngoi4:呆 ngoi6:礙碍外閡 ngok3:堊 ngok6:岳嶽愕萼鄂鍔鱷噩顎樂乐 ngon1:銨 ngon6:岸 ngong4:昂
ngou3:懊襖 ngou4:聱鼇翱熬遨鏖嗷 ngou6:傲敖 nik1:暱匿 nim1:黏稔拈 nim2:捻 nim6:唸念 nin4:年 nin5:涊 ning4:嚀獰寧宁 ning6:佞濘
nip6:捏涅鑷聶躡鎳 niu5:嬝裊鳥鸟 niu6:尿 no4:挪 no6:懦糯 noeng4:孃娘 noi6:奈內耐内 nok6:諾诺 nong4:瓤囊 nong5:曩 nou4:奴駑
nou5:努弩瑙腦脑惱恼 nou6:怒 nung4:噥穠膿農儂濃浓 nyun5:暖 nyun6:嫩 o1:柯軻婀喔 o2:哦 oi1:哀 oi2:靄噯 oi3:愛璦爱 ok3:惡恶 on1:安氨鞍
on3:按 ong1:骯 ong3:盎 ou2:媼 ou3:澳奧奥噢 paa1:趴 paa2:扒 paa3:怕 paa4:杷爬琶耙 paai2:牌 paai3:派 paai4:俳排 paak1:啪
paak3:珀檗蘗拍柏魄帕泊舶 paan1:攀 paan3:盼 paang1:烹 paang4:鵬棚澎膨彭 paang5:棒 paau1:拋抛 paau2:跑 paau3:皰砲豹炮
paau4:匏庖鑤刨咆 pai1:批紕 pai5:睥 pan3:噴 pan4:貧顰瀕頻 pan5:牝 pang4:朋硼憑凭 pat1:匹疋 pei1:丕呸披鈹 pei2:鄙仳 pei3:屁譬
pei4:枇琵疲陴鼙毗皮脾埤 pei5:婢 pek3:劈 peng4:平 pik1:癖霹僻闢辟 pin1:偏篇編翩编蝙 pin3:騙骗遍片 pin4:胼駢 ping1:姘娉砰 ping3:聘騁拼拚
ping4:坪枰萍評蘋抨瓶屏 pit3:撇瞥 piu1:飄飘縹 piu3:漂驃票 piu4:瓢嫖 piu5:瞟鰾剽 po1:棵 po2:叵頗 po3:破 po4:婆 pok3:璞噗粕釙樸朴
pong1:乓 pong3:謗 pong4:旁滂螃龐傍膀 pong5:蚌 pou1:鋪铺 pou2:普溥譜圃浦脯 pou4:匍菩葡袍蒲 pou5:抱泡 pui1:胚 pui3:佩沛珮配
pui4:徘裴賠陪培 pui5:倍蓓 pun1:潘 pun2:盤盘 pun3:判 pun4:槃磐盆蟠 pung2:捧 pung3:碰踫 pung4:蓬篷 put3:潑醱 saa1:砂紗裟鯊纱莎沙卅
saa2:灑耍洒 saai2:徙璽 saai3:曬哂晒 saam1:衫三芟 saam2:糝 saan1:刪山栓珊舢跚閂姍拴柵 saan2:散潸 saan3:傘汕疝篡訕涮 saan4:潺孱
saang1:笙生 saang2:省 saap3:霎颯圾 saat3:撒煞殺薩剎刹 saau1:梢捎鞘 saau2:稍 saau3:哨 sai1:犀西篩 sai2:駛驶洗 sai3:勢势世婿細细
sai6:筮誓逝噬 sak1:塞 sam1:森深心琛芯 sam2:嬸審瀋沈 sam3:沁滲渗 sam4:岑忱涔諶 sam6:甚 san1:伸新申砷紳莘薪辛鋅身 san3:呻 san4:宸晨辰神臣蜃
san5:脤 san6:慎腎 sang1:牲甥 sap1:溼濕湿 sap6:十拾 sat1:室瑟膝虱蝨失 sat6:實实 sau1:修收脩羞蒐颼餿 sau2:叟藪嗾守手搜艘首狩
sau3:獸瘦秀繡鏽兽绣嗽漱擻 sau4:愁仇 sau6:售壽授綬受 se1:賒些 se2:寫写捨瀉舍 se3:卸赦 se4:蛇 se5:社 se6:麝射 sei2:死 sei3:四 sek3:錫锡
sek6:碩石 seng1:腥 seoi1:綏胥雖需須虽睢衰须 seoi2:水 seoi3:歲岁帥碎稅 seoi4:陲垂誰谁 seoi5:緒绪髓絮 seoi6:燧瑞睡墅彗悴瘁祟穗萃誶遂邃隧淬粹
seon1:荀詢殉洵徇 seon2:榫筍 seon3:巽汛瞬舜訊迅遜信 seon4:唇淳脣醇馴驯純纯 seon6:順顺 seot1:卹恤戌蟀摔 seot6:朮述術
si1:尸屍師廝獅私絲詩鷥丝师诗司嘶撕斯思施 si2:史屎使 si3:嗜弒駟泗肆試试肄 si4:塒時时匙 si5:市 si6:仕事侍是氏示視豉视士
sik1:嗇奭媳式悉拭昔淅潟熄穡色蜥蟋軾息惜晰析識釋飾释饰识適适 sik2:食 sik6:蝕蚀 sim2:閃陝闪 sim4:蟾嬋禪蟬澶 sim6:贍 sin1:仙秈先鮮鲜 sin2:癬蘚銑
sin3:煽腺扇線霰线 sin5:鱔 sin6:善擅繕膳羨羡倩 sing1:升昇猩陞惺星旌聲声 sing2:繩绳醒 sing3:性聖勝姓圣胜 sing4:丞乘承誠诚城成 sing6:賸盛
sip3:懾涉燮歙攝摄 sit3:屑楔竊薛褻泄洩紲 siu1:宵消瀟燒硝簫蕭逍銷霄潇烧萧 siu2:小少篠 siu3:笑嘯 siu4:韶 siu6:兆紹肇邵 so1:唆娑梭梳簑蓑蔬疏嗦
so2:所瑣鎖锁 so4:傻 soek3:鑠削爍 soeng1:傷商孀廂殤湘瓖箱襄觴鑲霜伤厢雙双 soeng2:想賞赏相 soeng4:償嘗嚐嫦常徜裳 soeng6:上尚 soi1:腮鰓
sok3:朔塑索 song1:桑嗓 song2:塽爽 song3:喪丧 sou1:囌搔甦穌繅酥騷稣蘇苏 sou2:嫂 sou3:溯素訴诉嗉掃扫數数 suk1:倏叔夙粟縮肅蓿宿
suk6:塾孰淑熟蜀菽贖屬属 sung1:崧嵩淞 sung2:悚慫聳 sung3:宋送 sung4:崇 syu1:抒書樞舒輸书输 syu2:暑黍鼠 syu3:庶恕戍 syu4:殊藷薯 syu6:豎樹树
syun1:宣痠蓀酸飧孫 syun2:損损選选 syun3:算蒜渲 syun4:漩璿旋船 syun5:吮 syun6:篆鐫 syut3:說说雪 taa1:她它牠他 taai3:態汰泰态太貸
taam1:貪贪 taam3:探 taam4:曇潭痰談谈覃譚 taan1:坍攤灘摊癱 taan2:坦袒毯疸 taan3:歎炭碳嘆 taan4:壇檀 taap3:榻塌塔遢 taat3:躂韃撻
tai1:銻梯 tai2:體体睇 tai3:剃屜替涕屉嚏締蒂 tai4:啼緹隄堤提題题蹄 tai5:娣 tan1:吞飩 tang4:滕籐謄藤疼騰腾 tau1:偷 tau3:透 tau4:投頭头骰
tek3:踢 teng5:艇 teoi1:推 teoi2:腿 teoi3:退蛻褪 teoi4:頹 teon1:湍 teon5:盾 tik1:惕剔慝 tim1:添 tim2:忝 tim4:恬甜
tin1:天 tin2:腆 tin4:畋闐填滇田 ting1:廳 ting3:聽听 ting4:廷蜓霆停婷亭庭 ting5:梃挺 tip3:帖貼贴 tit3:鐵餮铁 tiu1:佻挑 tiu3:眺覜跳
tiu4:蜩迢條条調调 tiu5:窕 to1:拖 to3:唾 to4:沱跎鴕駝佗舵陀 to5:妥橢 toi1:胎 toi2:檯 toi4:抬薹跆颱苔台臺 toi5:怠殆 tok3:柝託托拓
tong1:鏜湯 tong2:儻淌躺倘帑 tong3:燙熨趟 tong4:塘瑭螳醣唐堂棠糖膛瞠搪 tou1:滔絛韜饕 tou2:土討禱祷 tou3:兔套菟吐
tou4:啕圖檮淘濤逃途酴图屠徒掏桃萄陶塗荼 tou5:肚 tuk1:禿 tung1:通囪 tung2:桶統筒 tung3:痛 tung4:彤桐潼瞳童銅僮同 tyun4:糰臀豚團团囤屯
tyut3:脫脱 uk1:屋 ung3:甕 waa1:哇蛙娃窪譁嘩 waa4:樺華华 waa5:踝 waa6:話话 waai1:歪 waai4:懷槐淮怀 waai6:壞坏 waak6:劃惑或畫画划
waan1:彎弯灣湾 waan2:綰玩 waan4:寰澴頑顽環還鍰还 waan5:輓挽 waan6:宦幻患豢 waang4:橫横 waat3:挖斡 waat6:猾滑 wai1:威逶崴倭
wai2:毀燬諉毁委痿位萎喟 wai3:慰畏穢褽餵秽喂蔚 wai4:帷幃惟濰違闈圍維遺围遗唯为為 wai5:偉葦伟緯諱韋讳卉 wai6:惠渭胃蕙衛謂谓慧 wan1:塭氳溫瘟温 wan2:穩稳
wan3:慍醞 wan4:勻昀紜耘芸餛魂琿暈云雲 wan5:尹殒允隕韻韵蘊 wan6:運运混渾 wang4:宏弘泓閎 wat1:屈 wik6:域 wing1:扔 wing4:榮荣嶸 wing5:永
wing6:泳穎詠 wo1:窩萵鍋窝堝媧渦蝸涡撾 wo4:禾和 wo6:禍 wok6:濩獲穫获瓠 wong1:汪尢 wong2:枉 wong4:徨惶湟煌璜皇磺篁蝗遑隍凰簧黃黄韹王 wong5:往
wong6:旺 wu1:嗚圬烏鎢乌汙污 wu2:糊捂塢 wu4:弧狐瑚葫蝴鬍壺湖胡 wu6:互戶扈沍滬護护芋 wui1:偎煨猥 wui4:徊茴蛔迴回 wui5:會会 wui6:匯燴彙汇 wun1:剜
wun2:碗腕皖惋豌 wun4:垣桓洹緩媛援 wun6:喚奐換渙煥瘓换 wut6:活 zaa1:偺咱揸渣吒砟喳 zaa3:搾榨炸詐蚱乍柞咋 zaai1:齋 zaai3:債 zaai6:寨
zaak3:窄責责笮 zaak6:摘擇擲謫宅澤躑翟 zaam1:簪 zaam2:斬眨 zaam3:蘸湛嶄 zaam6:暫站鏨暂 zaan2:盞棧 zaan3:贊瓚讚赞撰 zaan6:綻賺僎
zaang1:箏筝崢 zaang3:諍 zaang6:掙 zaap3:匝砸 zaap6:閘習襲雜习杂集什 zaat3:紮扎軋札 zaau1:嘲 zaau2:找爪肘帚抓 zaau3:罩 zaau6:驟骤
zai1:擠躋劑 zai2:囝仔 zai3:制製際际掣祭霽濟 zai6:滯滞 zak1:側仄則则 zam1:砧箴斟針 zam2:枕怎 zam3:浸 zam6:朕鴆 zan1:珍真 zan2:縝
zan3:賑震圳振鎮镇甽 zan6:陣阵 zang1:僧增憎猙睜曾繒錚爭争 zang6:贈赠 zap1:執汁执 zat1:質质 zat6:蛭姪嫉疾窒 zau1:周啾州洲舟週鄒鄹陬啁揪 zau2:走酒
zau3:咒晝奏皺縐皱 zau6:冑宙就岫籀紂胄袖 ze1:遮嗟啫 ze2:者赭姐這这 ze3:蔗鷓借 ze6:榭謝 zek3:摭隻炙脊瘠 zek6:蓆 zeng2:井 zeng6:鄭
zeoi1:狙隹椎疽砠追錐 zeoi2:嘴咀齟沮 zeoi3:最醉惴蕞 zeoi6:敘罪叙墜序聚贅綴缀 zeon1:榛樽津臻肫諄遵 zeon2:准準燼 zeon3:俊峻晉縉進駿进浚竣濬雋
zeon6:盡尽儘 zeot1:卒怵 zi1:之卮咨姿孜支梔淄緇肢脂蜘諮貲資輜錙髭孳枝滋玆知茲吱芝齜恣 zi2:咫址指旨梓止滓籽紫芷趾姊子寺祉紙衹纸祗只訾 zi3:志摯智痣置至誌輊挚緻致躓
zi6:嗣巳痔祀稚飼伺字治耜雉兕自峙 zik1:勣稷積職蹟职績跡鯽即漬織织嘖磧唧 zik6:值寂植殖汐矽籍夕席直藉 zim1:尖瞻詹譫霑沾臢 zim3:佔占 zim6:漸渐 zin1:氈煎箋韉湔羶
zin2:剪展闡輾碾 zin3:箭薦戰荐顫餞战墊 zin6:賤 zing1:偵怔晶楨睛禎蒸貞精征徵 zing2:整 zing3:政証證证症癥正 zing6:靖淨靜静剩阱 zip3:接楫輒囁
zit3:哲櫛浙節蜇节折 zit6:截捷睫 ziu1:椒焦礁招蕉 ziu2:沼剿勦 ziu3:照醮詔炤 ziu6:召趙嚼 zo2:阻俎左咗 zo3:詛诅佐 zo6:助座 zoek3:妁爵酌斫雀棹
zoek6:著着 zoeng1:彰樟漳漿獐璋章蟑張张將将 zoeng2:掌槳獎蔣奖長长 zoeng3:幛瘴脹賬醬障账帳漲帐 zoeng6:像橡象丈匠杖仗 zoi1:哉栽災 zoi2:宰
zoi3:再載载 zoi6:在 zok3:作昨 zok6:擢濯鑿 zong1:妝莊裝贓妆装樁髒臧奘 zong3:葬壯壮 zong6:狀撞幢 zou1:租糟遭 zou2:早棗祖組藻蚤 zou3:灶
zou6:做祚皂造 zuk1:囑燭矚竹竺筑築嘱捉祝粥觸足 zuk6:俗濁族續躅軸逐鏃鐲续妯 zung1:宗忠棕盅終舂蹤鍾鐘终踪钟中忪綜鬃淙 zung2:總腫总傯種粽踵种 zung3:眾众縱纵
zung6:仲訟誦頌颂重 zyu1:侏株珠硃蛛誅諸豬跦朱茱銖 zyu2:主拄渚煮枓 zyu3:注蛀註鑄駐铸驻 zyu6:住箸 zyun1:專磚顓专砖尊 zyun2:撙纂囀 zyun3:轉转鑽钻
zyut3:拙輟啜 zyut6:絕绝黜
"""

READ_AS = dict(entry.split(':') for entry in _TABLE.split())
