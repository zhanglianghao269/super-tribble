import random

time_library = [
    "清晨七点", "上午十点", "中午十二点半", "下午三点", "傍晚六点", "晚上八点", "深夜十一点",
    "周一早上", "周三下午", "周五晚上", "周末午后", "节假日的清晨"
]

style_templates = {
    "治愈风": {
        "开心": {
            "美食": [
                "{time}，煮了一碗加了溏心蛋的番茄牛肉面，热汤裹着面条滑进嘴里，瞬间把烦恼都冲没了。{feeling}{saying}",
                "{time}，咬了一口刚出炉的蛋挞，酥皮在嘴里散开，蛋液的甜香漫开来，连风都变得温柔了。{feeling}{saying}"
            ],
            "出行": [
                "{time}，骑着单车沿着河岸慢慢晃，风把头发吹得乱乱的，却意外地舒服。{feeling}{saying}",
                "{time}，在公园的长椅上坐了半小时，看鸽子们追着面包屑跑，心情跟着它们一起蹦跶。{feeling}{saying}"
            ],
            "宅家": [
                "{time}，窝在沙发上盖着毛毯看老电影，怀里还抱着刚冲好的热可可，幸福得冒泡。{feeling}{saying}",
                "{time}，收拾了半天房间，看着整整齐齐的书架和衣柜，心里满满都是成就感。{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，和闺蜜挤在奶茶店的小角落，聊八卦聊到嗓子发哑，笑到直不起腰。{feeling}{saying}",
                "{time}，跟哥们打了一下午篮球，虽然出了一身汗，但痛快得很。{feeling}{saying}"
            ],
            "独处": [
                "{time}，一个人戴着耳机走在林荫道上，听着喜欢的歌，感觉全世界都安静了。{feeling}{saying}",
                "{time}，在书店里蹲了好久，终于找到那本找了很久的书，满足感油然而生。{feeling}{saying}"
            ]
        },
        "平淡": {
            "美食": [
                "{time}，随便煮了碗面加个蛋，味道普普通通，但填饱肚子也挺满足的。{feeling}{saying}",
                "{time}，喝了杯温白开，吃了个苹果，简简单单的也挺好。{feeling}{saying}"
            ],
            "出行": [
                "{time}，坐地铁去了趟超市，人不多不少，安安静静的。{feeling}{saying}",
                "{time}，在小区里散了散步，看看花看看草，没什么特别的。{feeling}{saying}"
            ],
            "宅家": [
                "{time}，瘫在沙发上刷了会儿手机，时间不知不觉就过去了。{feeling}{saying}",
                "{time}，把攒了几天的衣服洗了，看着阳台上挂着的衣服，也算做了件事。{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，跟朋友通了个电话，聊聊近况，平平常常的。{feeling}{saying}",
                "{time}，跟同事一起吃了午饭，随便聊了几句，没什么特别的。{feeling}{saying}"
            ],
            "独处": [
                "{time}，一个人坐在窗边发了会儿呆，脑子里空空的，也挺好。{feeling}{saying}",
                "{time}，翻了翻以前的照片，看着看着就笑了，没什么特别的情绪。{feeling}{saying}"
            ]
        },
        "小委屈": {
            "美食": [
                "{time}，想喝的奶茶卖完了，随便买了一杯，味道怪怪的，有点难过。{feeling}{saying}",
                "{time}，煮的饭糊了，只能吃外卖，今天运气好像不太好。{feeling}{saying}"
            ],
            "出行": [
                "{time}，出门没带伞，突然下起小雨，淋得肩膀都湿了。{feeling}{saying}",
                "{time}，等了好久的公交都没来，只好打车，花了不少钱。{feeling}{saying}"
            ],
            "宅家": [
                "{time}，追的剧更新了，结果剧情太虐，看得我眼泪汪汪。{feeling}{saying}",
                "{time}，把刚整理好的文件弄乱了，又要重新来，有点心累。{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，跟朋友约好见面，结果他临时爽约了，有点小失落。{feeling}{saying}",
                "{time}，跟朋友开玩笑，结果他好像生气了，有点不知所措。{feeling}{saying}"
            ],
            "独处": [
                "{time}，想找个人说话，翻了翻通讯录，却不知道打给谁。{feeling}{saying}",
                "{time}，听了首悲伤的歌，突然就想起了以前的事，有点难过。{feeling}{saying}"
            ]
        },
        "小惊喜": {
            "美食": [
                "{time}，随便买的面包居然有我最爱的夹心，太开心了！{feeling}{saying}",
                "{time}，妈妈寄来的特产到了，全是我小时候爱吃的，感动。{feeling}{saying}"
            ],
            "出行": [
                "{time}，在路上偶遇了好久不见的老同学，太巧了！{feeling}{saying}",
                "{time}，抬头就看见了彩虹，今天的运气也太好了吧！{feeling}{saying}"
            ],
            "宅家": [
                "{time}，在旧衣服口袋里翻出了一百块钱，意外之财！{feeling}{saying}",
                "{time}，养的多肉居然开花了，小小的花骨朵太可爱了。{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，朋友突然送了我喜欢的周边，惊喜到尖叫！{feeling}{saying}",
                "{time}，跟朋友视频，她居然在我家楼下，太惊喜了！{feeling}{saying}"
            ],
            "独处": [
                "{time}，写的文章居然被喜欢的博主点赞了，开心到飞起！{feeling}{saying}",
                "{time}，随手画的画居然还挺好看，有点小骄傲。{feeling}{saying}"
            ]
        }
    },
    "搞怪风": {
        "开心": {
            "美食": [
                "{time}，一口气吃了三个冰淇淋，肚子圆滚滚的像个球，爽到爆炸！{feeling}{saying}",
                "{time}，把辣条和酸奶混着吃，居然意外的好吃，我真是个天才！{feeling}{saying}"
            ],
            "出行": [
                "{time}，踩水坑踩得浑身是泥，像个刚从泥里爬出来的小怪物，哈哈！{feeling}{saying}",
                "{time}，在大街上跟着广场舞大妈跳了一段，居然有人给我鼓掌，太社死了但好开心！{feeling}{saying}"
            ],
            "宅家": [
                "{time}，把自己裹成粽子在沙发上滚来滚去，差点滚到地上，笑死！{feeling}{saying}",
                "{time}，对着镜子学了半小时表情包，脸都僵了，但是太好玩了！{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，跟朋友玩真心话大冒险，输了去给陌生人送糖，尴尬到抠脚但好刺激！{feeling}{saying}",
                "{time}，给朋友画了个丑丑的妆，她居然还发朋友圈，真是相爱相杀！{feeling}{saying}"
            ],
            "独处": [
                "{time}，一个人在房间里开演唱会，麦克风是拖鞋，观众是枕头，嗨到不行！{feeling}{saying}",
                "{time}，把家里的猫咪打扮成小狮子，它一脸嫌弃的样子太好笑了！{feeling}{saying}"
            ]
        },
        "平淡": {
            "美食": [
                "{time}，吃了个平平无奇的包子，没什么特别的，就那样吧。{feeling}{saying}",
                "{time}，喝了杯白开水，没味道，但是挺解渴的。{feeling}{saying}"
            ],
            "出行": [
                "{time}，坐了半天车，看了半天风景，没什么特别的，就是有点累。{feeling}{saying}",
                "{time}，在街上走了一圈，人挺多的，没什么好玩的。{feeling}{saying}"
            ],
            "宅家": [
                "{time}，瘫了一天，啥也没干，感觉自己像个废人，哈哈。{feeling}{saying}",
                "{time}，刷了一天手机，眼睛都疼了，但是停不下来。{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，跟朋友聊了半天，也没聊出什么特别的，就是瞎扯。{feeling}{saying}",
                "{time}，跟朋友打游戏，输了一晚上，有点郁闷但也还行。{feeling}{saying}"
            ],
            "独处": [
                "{time}，一个人发呆发了半天，脑子里啥也没想，挺放空的。{feeling}{saying}",
                "{time}，数了半天天花板上的纹路，数到一半忘了，又重新数。{feeling}{saying}"
            ]
        },
        "小委屈": {
            "美食": [
                "{time}，买的冰淇淋掉地上了，心疼得想哭，我的冰淇淋啊！{feeling}{saying}",
                "{time}，点的外卖送错了，还不给退，太倒霉了吧！{feeling}{saying}"
            ],
            "出行": [
                "{time}，出门踩了狗屎，运气差到爆炸，今天不宜出门啊！{feeling}{saying}",
                "{time}，坐地铁被人踩了脚，还没道歉，气死我了！{feeling}{saying}"
            ],
            "宅家": [
                "{time}，打游戏连输十把，队友都是猪吗？太委屈了！{feeling}{saying}",
                "{time}，追剧的时候广告弹个不停，充了会员还弹，太坑了！{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，跟朋友吵架了，明明不是我的错，他还不理我，哼！{feeling}{saying}",
                "{time}，约好一起出去玩，结果他们忘了叫我，有点小难过。{feeling}{saying}"
            ],
            "独处": [
                "{time}，一个人看恐怖片，吓到不敢上厕所，太惨了！{feeling}{saying}",
                "{time}，想点外卖发现余额不足，太尴尬了，只能吃泡面。{feeling}{saying}"
            ]
        },
        "小惊喜": {
            "美食": [
                "{time}，买的泡面居然有双份调料包，赚大发了！{feeling}{saying}",
                "{time}，咬苹果咬出了糖心，太幸运了吧！{feeling}{saying}"
            ],
            "出行": [
                "{time}，赶地铁刚好赶上最后一班，太惊险太刺激了！{feeling}{saying}",
                "{time}，在路上捡到了一块钱，虽然不多，但也是意外之财啊！{feeling}{saying}"
            ],
            "宅家": [
                "{time}，开盲盒开出了隐藏款，激动得跳起来！{feeling}{saying}",
                "{time}，手机掉到沙发缝里，居然还找到一支失踪已久的口红！{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，朋友说要给我个惊喜，结果是我想要了好久的手办！{feeling}{saying}",
                "{time}，跟朋友打赌赢了，他请我吃了顿大餐，太爽了！{feeling}{saying}"
            ],
            "独处": [
                "{time}，随手抽了个奖，居然中了三等奖，虽然是个杯子，但也开心！{feeling}{saying}",
                "{time}，把旧手机修好，里面居然有好多以前的照片，太惊喜了！{feeling}{saying}"
            ]
        }
    },
    "文艺风": {
        "开心": {
            "美食": [
                "{time}，阳光透过窗棂洒在木质餐桌上，一杯温茶配着刚烤好的曲奇，香气氤氲成诗。{feeling}{saying}",
                "{time}，咬一口酸甜的草莓，汁水在舌尖绽放，仿佛把整个春天都吃进了嘴里。{feeling}{saying}"
            ],
            "出行": [
                "{time}，风卷起梧桐叶在脚下旋转，我踩着落叶的节拍，走进一幅流动的画里。{feeling}{saying}",
                "{time}，坐在江边看夕阳把江水染成金红，渔舟唱晚，岁月静好。{feeling}{saying}"
            ],
            "宅家": [
                "{time}，翻一本旧书，指尖滑过泛黄的纸页，时光仿佛也慢了下来。{feeling}{saying}",
                "{time}，听着雨声弹钢琴，音符和雨滴交织成一曲动人的乐章。{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，与老友对坐饮茶，不言不语却心意相通，君子之交淡如水。{feeling}{saying}",
                "{time}，和闺蜜一起看展，在喜欢的画作前驻足，相视一笑便懂彼此心意。{feeling}{saying}"
            ],
            "独处": [
                "{time}，一个人去看话剧，结束后在剧场外的长椅上坐了好久，思绪万千。{feeling}{saying}",
                "{time}，在书房里写了一下午字，墨香萦绕，心也跟着静了下来。{feeling}{saying}"
            ]
        },
        "平淡": {
            "美食": [
                "{time}，一碗清粥一碟小菜，简简单单，却也有滋有味。{feeling}{saying}",
                "{time}，泡了杯菊花茶，看着花瓣在水中舒展，日子就这么慢悠悠地过。{feeling}{saying}"
            ],
            "出行": [
                "{time}，走在熟悉的街道上，看着行人来来往往，平凡的日子也有别样的风景。{feeling}{saying}",
                "{time}，在公园的湖边坐了会儿，看湖水泛起涟漪，心也跟着平静。{feeling}{saying}"
            ],
            "宅家": [
                "{time}，整理旧物，翻出几张老照片，回忆慢慢涌上心头。{feeling}{saying}",
                "{time}，听着收音机里的老歌，做着简单的家务，时光静好。{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，跟朋友通了个电话，聊聊近况，平平淡淡却很温暖。{feeling}{saying}",
                "{time}，和同事一起喝下午茶，随便聊几句，也挺惬意的。{feeling}{saying}"
            ],
            "独处": [
                "{time}，一个人在阳台上看云卷云舒，什么都不想，也挺好。{feeling}{saying}",
                "{time}，读了几页诗，有些句子没读懂，但感觉很美。{feeling}{saying}"
            ]
        },
        "小委屈": {
            "美食": [
                "{time}，想喝的咖啡卖完了，随便买了一杯，苦得让人皱眉。{feeling}{saying}",
                "{time}，煮的汤咸了，喝了一口就放下了，有点扫兴。{feeling}{saying}"
            ],
            "出行": [
                "{time}，出门下雨了，没带伞，雨丝打湿了发梢，有点凉。{feeling}{saying}",
                "{time}，在书店找了好久的书，结果卖完了，有点失落。{feeling}{saying}"
            ],
            "宅家": [
                "{time}，写的文章被退稿了，有点难过，但还是要继续写。{feeling}{saying}",
                "{time}，养的花枯萎了，看着凋零的花瓣，有点伤感。{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，跟朋友聊心事，他好像没听懂，有点无奈。{feeling}{saying}",
                "{time}，约好一起去旅行，结果他临时有事去不了，有点遗憾。{feeling}{saying}"
            ],
            "独处": [
                "{time}，听着悲伤的歌，想起了以前的事，眼泪不自觉地掉了下来。{feeling}{saying}",
                "{time}，想写点东西，却半天写不出一个字，有点烦躁。{feeling}{saying}"
            ]
        },
        "小惊喜": {
            "美食": [
                "{time}，在面包店随便买的法棍，居然外酥里软，太惊喜了！{feeling}{saying}",
                "{time}，朋友寄来的茶叶，泡开后香气四溢，仿佛闻到了春天的味道。{feeling}{saying}"
            ],
            "出行": [
                "{time}，在路上偶遇了一位诗人，聊了几句，受益匪浅。{feeling}{saying}",
                "{time}，抬头看见了双彩虹，太幸运了，赶紧许了个愿。{feeling}{saying}"
            ],
            "宅家": [
                "{time}，在旧书里翻出了一张以前写的诗，写得还不错，有点小骄傲。{feeling}{saying}",
                "{time}，养的兰花居然开了，淡淡的香气弥漫整个房间，太惊喜了！{feeling}{saying}"
            ],
            "和朋友相处": [
                "{time}，跟朋友聊起喜欢的作家，居然跟我一样，太有缘分了！{feeling}{saying}",
                "{time}，朋友送给我一本签名版的书，是我最喜欢的作者，太感动了！{feeling}{saying}"
            ],
            "独处": [
                "{time}，随手写的小诗，居然越看越喜欢，有点小开心。{feeling}{saying}",
                "{time}，在音乐软件上发现了一首好听的歌，循环了一下午。{feeling}{saying}"
            ]
        }
    },
    "极简风": {
        "开心": {
            "美食": [
                "{time}，吃了好吃的。{ending}",
                "{time}，喝了杯热饮。{ending}"
            ],
            "出行": [
                "{time}，出去散步了。{ending}",
                "{time}，看到好看的风景。{ending}"
            ],
            "宅家": [
                "{time}，宅在家。{ending}",
                "{time}，做了喜欢的事。{ending}"
            ],
            "和朋友相处": [
                "{time}，跟朋友一起玩。{ending}",
                "{time}，跟朋友聊天。{ending}"
            ],
            "独处": [
                "{time}，一个人待着。{ending}",
                "{time}，做自己的事。{ending}"
            ]
        },
        "平淡": {
            "美食": [
                "{time}，吃了饭。{ending}",
                "{time}，喝了水。{ending}"
            ],
            "出行": [
                "{time}，出门了。{ending}",
                "{time}，走了走。{ending}"
            ],
            "宅家": [
                "{time}，在家。{ending}",
                "{time}，待着。{ending}"
            ],
            "和朋友相处": [
                "{time}，跟朋友见了面。{ending}",
                "{time}，聊了几句。{ending}"
            ],
            "独处": [
                "{time}，一个人。{ending}",
                "{time}，安静待着。{ending}"
            ]
        },
        "小委屈": {
            "美食": [
                "{time}，没吃到想吃的。{ending}",
                "{time}，东西不好吃。{ending}"
            ],
            "出行": [
                "{time}，出门不顺。{ending}",
                "{time}，天气不好。{ending}"
            ],
            "宅家": [
                "{time}，在家也烦。{ending}",
                "{time}，不顺心。{ending}"
            ],
            "和朋友相处": [
                "{time}，跟朋友闹别扭。{ending}",
                "{time}，有点小矛盾。{ending}"
            ],
            "独处": [
                "{time}，一个人难过。{ending}",
                "{time}，心情不好。{ending}"
            ]
        },
        "小惊喜": {
            "美食": [
                "{time}，吃到好吃的。{ending}",
                "{time}，意外的美食。{ending}"
            ],
            "出行": [
                "{time}，遇到好事。{ending}",
                "{time}，意外的惊喜。{ending}"
            ],
            "宅家": [
                "{time}，在家也有惊喜。{ending}",
                "{time}，意外之喜。{ending}"
            ],
            "和朋友相处": [
                "{time}，朋友给的惊喜。{ending}",
                "{time}，跟朋友有好事。{ending}"
            ],
            "独处": [
                "{time}，一个人的惊喜。{ending}",
                "{time}，意外的开心。{ending}"
            ]
        }
    }
}

feeling_library = {
    "治愈风": {
        "开心": ["感觉整个人都暖乎乎的。", "心里像装了棉花糖一样甜。", "幸福指数爆表！"],
        "平淡": ["平平淡淡的，也挺好。", "没什么特别的感觉，就是很舒服。", "日子就该这样慢慢过。"],
        "小委屈": ["有点小难过，不过没关系。", "心里闷闷的，想抱抱自己。", "希望明天会好一点。"],
        "小惊喜": ["太开心了，简直不敢相信！", "心里美滋滋的，像吃了蜜一样。", "今天真是幸运的一天！"]
    },
    "搞怪风": {
        "开心": ["哈哈哈太爽了！", "我要上天了！", "开心到变形！"],
        "平淡": ["就那样吧，害。", "平平无奇的一天。", "还行还行。"],
        "小委屈": ["呜呜呜太惨了！", "宝宝心里苦啊！", "我太难了！"],
        "小惊喜": ["哇塞太牛了！", "我是不是在做梦？", "今天开挂了吧！"]
    },
    "文艺风": {
        "开心": ["心中充满了暖意。", "仿佛被温柔包围。", "这便是人间清欢吧。"],
        "平淡": ["岁月静好，现世安稳。", "平淡之中亦有真味。", "人生百味，平淡是真。"],
        "小委屈": ["心中泛起一丝苦涩。", "难免有些怅然若失。", "眉间笼着淡淡的忧伤。"],
        "小惊喜": ["心中泛起一阵涟漪。", "仿佛收到了时光的礼物。", "这意外的美好，让人动容。"]
    },
    "极简风": {
        "开心": ["开心。", "挺好。", "舒服。"],
        "平淡": ["还行。", "一般。", "就这样。"],
        "小委屈": ["难过。", "烦。", "哎。"],
        "小惊喜": ["惊喜。", "不错。", "挺好。"]
    }
}

saying_library = {
    "治愈风": {
        "开心": ["原来快乐真的藏在这些小小的细节里呀。", "要一直保持这样的好心情哦。", "今天也是被温柔对待的一天呢。"],
        "平淡": ["日子嘛，平平淡淡才是真。", "这样的生活也挺好的。", "享受当下的每一刻吧。"],
        "小委屈": ["没关系的，一切都会好起来的。", "给自己一个大大的拥抱吧。", "明天又是新的一天了。"],
        "小惊喜": ["生活真是处处有惊喜啊。", "要相信美好的事情总会发生。", "今天真是个好日子呢。"]
    },
    "搞怪风": {
        "开心": ["今天也是元气满满的一天！", "我就是最靓的仔！", "快乐就是这么简单！"],
        "平淡": ["生活不就是这样嘛。", "凑合过呗，还能咋地。", "又是平凡的一天。"],
        "小委屈": ["我命由我不由天！", "明天又是一条好汉！", "这点小事难不倒我！"],
        "小惊喜": ["我果然是天选之子！", "运气来了挡都挡不住！", "今天真是我的幸运日！"]
    },
    "文艺风": {
        "开心": ["人间值得。", "岁月温柔以待。", "万物皆有欢喜处。"],
        "平淡": ["此中有真意，欲辨已忘言。", "闲看庭前花开花落。", "人间有味是清欢。"],
        "小委屈": ["人生不如意事十之八九。", "也无风雨也无晴。", "守得云开见月明。"],
        "小惊喜": ["柳暗花明又一村。", "蓦然回首，那人却在灯火阑珊处。", "无心插柳柳成荫。"]
    },
    "极简风": {
        "开心": ["真好。", "不错。", "可以。"],
        "平淡": ["就这样。", "还行。", "一般。"],
        "小委屈": ["没事。", "算了。", "哎。"],
        "小惊喜": ["不错。", "挺好。", "可以。"]
    }
}

styles = ["治愈风", "搞怪风", "文艺风", "极简风"]
moods = ["开心", "平淡", "小委屈", "小惊喜", "无特定情绪"]
topics = ["美食", "出行", "宅家", "和朋友相处", "独处"]

def generate_diary(style=None, mood=None, topic=None):
    if not style or style not in styles:
        style = random.choice(styles)
    if not mood or mood not in moods:
        mood = random.choice(moods[:-1])
    if mood == "无特定情绪":
        mood = random.choice(moods[:-1])
    if not topic or topic not in topics:
        topic = random.choice(topics)
    
    time_str = random.choice(time_library)
    
    templates = style_templates[style][mood][topic]
    template = random.choice(templates)
    
    feeling = random.choice(feeling_library[style][mood])
    saying = random.choice(saying_library[style][mood])
    
    diary = template.format(time=time_str, feeling=feeling, saying=saying)
    
    return diary

def main():
    print("=" * 50)
    print("欢迎使用随机心情日记生成器！")
    print("=" * 50)
    print()
    
    while True:
        print("请选择操作：")
        print("1. 随机生成日记")
        print("2. 自定义生成日记")
        print("3. 退出程序")
        print()
        
        choice = input("请输入选项 (1/2/3)：").strip()
        
        if choice == "1":
            print()
            diary = generate_diary()
            print("-" * 50)
            print(diary)
            print("-" * 50)
            print()
        elif choice == "2":
            print()
            print("可选风格：", "/".join(styles))
            style = input("请选择日记风格（不选则随机）：").strip()
            if not style:
                style = None
            
            print("可选情绪：", "/".join(moods))
            mood = input("请选择核心情绪（不选则随机）：").strip()
            if not mood:
                mood = None
            
            print("可选内容：", "/".join(topics))
            topic = input("请选择内容方向（不选则随机）：").strip()
            if not topic:
                topic = None
            
            print()
            diary = generate_diary(style, mood, topic)
            print("-" * 50)
            print(diary)
            print("-" * 50)
            print()
        elif choice == "3":
            print("感谢使用，再见！")
            break
        else:
            print("无效选项，请重新输入！")
            print()

if __name__ == "__main__":
    main()
