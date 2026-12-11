define _zh_notes = {
    "bernd": ("伯恩德与地下室", "在德语匿名图版 Krautchan 上，匿名发帖者默认也叫 Bernd。主角把自己和图版里那群宅友一起拿来开涮。把出门写成“成就解锁”，是把再普通不过的事夸成了游戏里的一项壮举。"),
    "hartz": ("哈茨四号", "Hartz IV 是故事创作年代德国求职者基本保障制度的俗称，对应当时的二级失业金。德语原文说的是怕补助再被扣一次，所以伯恩德宁愿搬到穷乡僻壤。"),
    "9000": ("九千多年", "《龙珠 Z》的老网梗。贝吉塔测到悟空的战斗力后惊呼“超过九千了！”游戏把同一句夸张的说法套到了老房子的年龄上。"),
    "dirndl": ("巴伐利亚裙子", "原文是 Dirndl，慕尼黑啤酒节常见的巴伐利亚传统女装。伯恩德幻想用 Windows 自带的画图软件设计这种衣服。"),
    "krautchan": ("Krautchan 与匿名图版", "Krautchan 曾是以德语为主的匿名图版，发帖常配图。伯恩德习惯了论坛里挑衅、互呛的说话方式，第一天上班迟到，一开口还是图版上那套。"),
    "ffff": ("满屏的 F", "这里是一声拖长的怒骂，用键盘连打 F 表示暴怒。紧接着的“木头网线”是伯恩德嫌乡下网速慢的说法。"),
    "bka": ("BKA 与啤酒节筹办局", "BKA 是德国联邦刑事警察局（Bundeskriminalamt）的简称。啤酒节筹办局是故事里的假门牌。“联邦机构郑重其事地筹办啤酒节”本身就是个荒诞笑点。"),
    "seks": ("S.E.K.S.", "德语版的 S.E.K.S. 念起来像 Sex，所以伯恩德当场听岔。英语版用 S.E.C.S. 保留同音。后面先抛了个粗俗全称，再给出正式部门名称，中文保留了先误会、再揭晓的顺序。"),
    "newbie": ("新蜜蜂", "Krautchan 在台词里简称 KC。原文 Neubiene 听起来像英语 newbie（新人），又可以拆成德语的 neu（新）和 Biene（蜜蜂）。前一句说的是论坛把输入的特定字词自动换成别的内容，新人很容易看懵。"),
    "cheese": ("芝士披萨", "Cheese Pizza 的首字母是 CP，和这段对话在影射的英文词组相同。帖子把非法影像说成食物，还接了“送披萨”的双关。"),
    "op": ("坐等楼主兑现.jpg", "OP 是 original poster，也就是楼主。“楼主兑现”指发帖人终于带来了自己许诺的更新。把整句话挤在一起，再加上 .jpg，是匿名图版常见的玩梗口吻，像是在念一张配图的文件名。"),
    "globefish": ("球鱼", "德语 Kugelfisch 本来指河豚，字面却是“球＋鱼”。伯恩德刚好在玩弹珠和鲱鱼的物品组合，临时给两样东西凑了个名字。"),
    "herring": ("罗恩·吉尔伯特和红鲱鱼", "罗恩·吉尔伯特是《猴岛的秘密》的设计者之一。原作里要用红鲱鱼打发拦路的巨魔。《翁特阿尔特巴赫》让伯恩德照搬老解法，结果被艾丽丝反问这有什么逻辑。英语里的 red herring 也指误导人的假线索。"),
    "fist": ("拳头和眼眶", "德语有句俗话 wie die Faust aufs Auge，字面是“像拳头撞上眼睛”，可以用来反讽两样东西配得离谱。伯恩德故意把 Auge 换成 Frauenauge，拿艾丽丝的女权立场开了个恶劣的玩笑。"),
    "pirate": ("伟大的海盗，伯恩刷·三犯木", "《猴岛》的主角叫 Guybrush Threepwood。德语版把名字改成带主角名的 Berndbrush，又把姓的一部分换成 Täter（作案者）。中文用“三犯木”保留人名和犯罪的双关。"),
}

init python:
    def _zh_show_note(note_id):
        if note_id in _zh_notes:
            renpy.show_screen("_zh_context_note", note_id=note_id)
            renpy.restart_interaction()

    config.hyperlink_handlers["zh-note"] = _zh_show_note

translate schinese style hyperlink_text:
    color "#ffc5dc"
    hover_color "#ffffff"
    underline True

screen _zh_context_note(note_id):
    zorder 105
    modal True
    add Solid("#0009")
    frame:
        align (0.5, 0.5)
        xmaximum 640
        background Solid("#30272e")
        padding (27, 23)
        vbox:
            spacing 12
            text _zh_notes[note_id][0] font _zh_font size 26 color "#ffd3e2"
            text _zh_notes[note_id][1] font _zh_font size 21 color "#ffffff"
            textbutton "返回对白":
                text_font _zh_font
                text_size 19
                text_color "#ffd3e2"
                action Hide("_zh_context_note")
    key "game_menu" action Hide("_zh_context_note")
