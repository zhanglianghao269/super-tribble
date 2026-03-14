import random
import re

TIME_LIBRARY = {
    "morning": ["清晨七点", "早上八点半", "上午十点", "早晨刚起床时", "阳光刚透进窗户时"],
    "noon": ["中午十二点", "午饭时间", "正午时分", "午休前", "太阳正晒的时候"],
    "afternoon": ["下午两点", "傍晚五点", "黄昏时分", "下午茶时间", "下班/放学路上"],
    "evening": ["晚上八点", "深夜十一点", "睡前半小时", "月亮出来时", "窗外开始安静时"],
    "any": ["今天", "这时候", "此时此刻", "某个时刻", "就在刚才"]
}

STYLE_LIBRARY = {
    "治愈风": {
        "openers": ["今天发现", "偶然间注意到", "突然意识到", "静静地体会到"],
        "details": ["暖暖的", "软软的", "甜甜的", "轻轻的", "慢慢的"],
        "endings": ["原来幸福这么简单", "被小确幸包围的感觉真好", "心里暖暖的", "一切都刚刚好"]
    },
    "搞怪风": {
        "openers": ["救命啊", "家人们谁懂啊", "笑不活了", "我真的会谢"],
        "details": ["离谱", "搞笑", "绝绝子", "破防了", "一整个大动作"],
        "endings": ["谁能想到啊", "太离谱了", "笑到肚子疼", "我服了"]
    },
    "文艺风": {
        "openers": ["时光深处", "岁月静好", "光影流转间", "风穿过走廊时"],
        "details": ["温柔", "静谧", "悠长", "缱绻", "澄澈"],
        "endings": ["时光不负有心人", "岁月安然", "此间温柔", "万物可爱"]
    },
    "极简风": {
        "openers": ["今日", "这天", "此时", "此刻"],
        "details": ["简单", "平静", "如常", "安稳", "平淡"],
        "endings": ["挺好", "足矣", "如此", "便好"]
    }
}

MOOD_LIBRARY = {
    "开心": {
        "feelings": ["开心极了", "超开心", "美滋滋的", "乐开花", "心情大好"],
        "actions": ["哼着歌", "蹦跶着", "笑眯眯的", "忍不住笑出声", "脚步都变轻了"]
    },
    "平淡": {
        "feelings": ["平平淡淡", "没什么特别", "波澜不惊", "安安稳稳", "如常"],
        "actions": ["按部就班", "慢慢来", "不紧不慢", "普普通通", "一如既往"]
    },
    "小委屈": {
        "feelings": ["有点小难过", "闷闷的", "委屈巴巴", "有点失落", "不开心"],
        "actions": ["耷拉着脑袋", "提不起劲", "默默叹气", "有点想哭", "打不起精神"]
    },
    "小惊喜": {
        "feelings": ["惊喜不已", "出乎意料", "超意外", "太惊喜了", "意想不到"],
        "actions": ["瞪大了眼睛", "忍不住欢呼", "心里砰砰跳", "不敢相信", "超激动"]
    },
    "无特定情绪": {
        "feelings": ["没什么感觉", "还好吧", "一般般", "就那样", "说不清"],
        "actions": ["照常", "随意", "随便", "无所谓", "顺其自然"]
    }
}

CONTENT_LIBRARY = {
    "美食": {
        "scenes": ["喝了杯奶茶", "吃了碗面", "啃了个汉堡", "尝了新蛋糕", "做了顿大餐"],
        "sensations": ["甜甜的", "暖暖的", "香喷喷的", "超满足", "太好吃了"]
    },
    "出行": {
        "scenes": ["逛了公园", "骑了单车", "散了散步", "去了书店", "走了很远的路"],
        "sensations": ["风吹着很舒服", "阳光很好", "空气很清新", "景色很美", "很放松"]
    },
    "宅家": {
        "scenes": ["看了部电影", "翻了几页书", "撸了猫", "追了剧", "发了会呆"],
        "sensations": ["很舒服", "很自在", "慢悠悠的", "很惬意", "很放松"]
    },
    "和朋友相处": {
        "scenes": ["聊了很久", "吃了火锅", "逛了街", "拍了好多照片", "哈哈大笑"],
        "sensations": ["超开心", "很放松", "太快乐了", "意犹未尽", "很舒服"]
    },
    "独处": {
        "scenes": ["听了音乐", "想了很多", "整理了房间", "喝了杯咖啡", "安静地坐着"],
        "sensations": ["很平静", "很自在", "很舒服", "难得的安静", "属于自己的时间"]
    }
}

INSIGHT_LIBRARY = {
    "治愈风": [
        "原来快乐真的藏在这些小小的烟火气里呀",
        "被温柔包围的感觉真好",
        "要好好收藏这些小确幸",
        "每一天都值得被好好对待"
    ],
    "搞怪风": [
        "这日子过得也太有意思了",
        "谁懂这种快乐啊",
        "我宣布今天是快乐日",
        "笑到脑袋发昏"
    ],
    "文艺风": [
        "时光清浅，岁月安然",
        "人间值得，未来可期",
        "以欢喜心，慢度日常",
        "热爱可抵岁月漫长"
    ],
    "极简风": [
        "简单就好",
        "平安喜乐",
        "知足常乐",
        "如此便好"
    ]
}

def generate_diary(style=None, mood=None, content=None):
    if style is None or style not in STYLE_LIBRARY:
        style = random.choice(list(STYLE_LIBRARY.keys()))
    if mood is None or mood not in MOOD_LIBRARY:
        mood = random.choice(list(MOOD_LIBRARY.keys()))
    if content is None or content not in CONTENT_LIBRARY:
        content = random.choice(list(CONTENT_LIBRARY.keys()))
    
    time_period = random.choice(list(TIME_LIBRARY.keys()))
    time_str = random.choice(TIME_LIBRARY[time_period])
    
    style_data = STYLE_LIBRARY[style]
    mood_data = MOOD_LIBRARY[mood]
    content_data = CONTENT_LIBRARY[content]
    
    opener = random.choice(style_data["openers"])
    detail = random.choice(style_data["details"])
    feeling = random.choice(mood_data["feelings"])
    action = random.choice(mood_data["actions"])
    scene = random.choice(content_data["scenes"])
    sensation = random.choice(content_data["sensations"])
    insight = random.choice(INSIGHT_LIBRARY.get(style, INSIGHT_LIBRARY["治愈风"]))
    
    templates = [
        "{time}，{opener}，{scene}，{sensation}，{feeling}，{action}。{insight}。",
        "{time}，{scene}，{sensation}，{feeling}，{insight}。",
        "{opener}，{time}，{scene}，{sensation}，{action}，{insight}。",
        "{time}，{feeling}，因为{scene}，{sensation}，{insight}。"
    ]
    
    template = random.choice(templates)
    diary = template.format(
        time=time_str,
        opener=opener,
        scene=scene,
        sensation=sensation,
        feeling=feeling,
        action=action,
        insight=insight
    )
    
    diary = re.sub(r'\s+', ' ', diary).strip()
    diary = diary.replace('，，', '，').replace('。。', '。')
    
    if len(diary) < 50:
        extra = random.choice([
            "就连空气都变得",
            "连周围的一切都显得",
            "这种感觉真的是",
            "突然就觉得"
        ]) + detail + "了。"
        diary = diary[:-1] + "，" + extra
    
    if len(diary) > 150:
        sentences = diary.split('。')
        if len(sentences) > 2:
            diary = '。'.join(sentences[:2]) + '。'
    
    return diary, style, mood, content

def main():
    print("=" * 50)
    print("🎭 随机心情日记生成器 🎭")
    print("=" * 50)
    print("\n可用选项（直接回车随机选择）：")
    print("风格：治愈风/搞怪风/文艺风/极简风")
    print("情绪：开心/平淡/小委屈/小惊喜/无特定情绪")
    print("内容：美食/出行/宅家/和朋友相处/独处")
    print("-" * 50)
    
    while True:
        print("\n请选择（输入q退出）：")
        style = input("日记风格：").strip()
        if style.lower() == 'q':
            break
        mood = input("核心情绪：").strip()
        if mood.lower() == 'q':
            break
        content = input("内容方向：").strip()
        if content.lower() == 'q':
            break
        
        if not style:
            style = None
        if not mood:
            mood = None
        if not content:
            content = None
        
        diary, selected_style, selected_mood, selected_content = generate_diary(style, mood, content)
        
        print("\n" + "=" * 50)
        print(f"📝 生成的日记（{selected_style}+{selected_mood}+{selected_content}）：")
        print("-" * 50)
        print(diary)
        print("=" * 50)
        
        again = input("\n是否重新生成？(y/n)：").strip().lower()
        if again != 'y':
            break
    
    print("\n👋 谢谢使用！祝你每天都有好心情！")

if __name__ == "__main__":
    main()
