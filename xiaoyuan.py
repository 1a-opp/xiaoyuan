import streamlit as st
from typing import List, Dict

# ---------------------- 1. 全局配置（适配手机端） ----------------------
# 设置页面标题与布局（宽屏/窄屏自动适配手机）
st.set_page_config(
    page_title="诗歌与代码的双向奔赴",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="collapsed"  # 隐藏侧边栏，节省手机屏幕空间
)

# 自定义样式（优化手机端文本/按钮显示）
st.markdown("""
<style>
/* 正文文本：手机端字体适中，行间距舒适 */
.stMarkdown p {
    font-size: 16px;
    line-height: 1.8;
    margin-bottom: 12px;
}
/* 分支按钮：手机端大小适配，颜色区分 */
.stButton > button {
    font-size: 15px;
    padding: 8px 16px;
    margin: 4px 2px;
    width: 100%;  /* 按钮占满宽度，手机点击更方便 */
}
/* 提示文本：醒目但不刺眼 */
.tip-text {
    color: #d32f2f;
    font-weight: bold;
    margin-top: 15px;
    font-size: 14px;
}
/* 剧情标题：区分章节感 */
.story-title {
    font-size: 18px;
    font-weight: bold;
    color: #1976d2;
    margin-bottom: 10px;
    border-left: 4px solid #1976d2;
    padding-left: 8px;
}
</style>
""", unsafe_allow_html=True)


# ---------------------- 2. 剧情状态管理（替代Pygame的StoryState，基于Streamlit会话） ----------------------
def init_story_state() -> None:
    """初始化剧情状态（Streamlit session_state 持久化数据，跨交互保留）"""
    if "story_state" not in st.session_state:
        st.session_state.story_state = {
            "anchor": 1,  # 主线锚点（1-6，确保对齐主线）
            "choices": [],  # 记录分支选择（结局呼应）
            "memories": [],  # 关键记忆点（感情细腻度载体）
            "misunderstanding": 0  # 误会等级（0=无/1=轻度/2=深度）
        }


# 快捷获取/更新状态
def get_state() -> Dict:
    return st.session_state.story_state


def update_state(key: str, value) -> None:
    st.session_state.story_state[key] = value


def add_choice(choice: str) -> None:
    """添加分支选择记录"""
    get_state()["choices"].append(choice)


def add_memory(memory: str) -> None:
    """添加关键记忆点"""
    get_state()["memories"].append(memory)


def update_misunderstanding(level: int) -> None:
    """更新误会等级（控制反转节奏）"""
    current = get_state()["misunderstanding"]
    update_state("misunderstanding", max(current, level))


# ---------------------- 3. 剧情文本库（完整保留原故事，适配Streamlit显示） ----------------------
class StoryText:
    @staticmethod
    def get_anchor_content() -> tuple[List[str], str]:
        """
        获取当前锚点的剧情文本与操作提示
        返回：(剧情文本列表, 操作提示)
        """
        state = get_state()
        anchor = state["anchor"]
        choices = state["choices"]
        memories = state["memories"]

        # 锚点1：被迫合作（3个分支，分离起点）
        if anchor == 1:
            title = "第一章：意外的跨专业组队"
            texts = [
                "开学季的校园里，社团招新海报贴满宣传栏。林微攥着文学社宣传单，逢人就介绍诗歌朗诵活动，眼睛亮得像藏了星光。",
                "而陈叙在科技实验室里敲代码——他的「古诗VR可视化」项目，想让人们身临其境感受诗中意，对外面的热闹充耳不闻。",
                "直到辅导员突然通知：「陈叙缺文学顾问，林微缺技术支持，你们组队做文化节展品！」",
                "陈叙皱眉（习惯独自写代码），林微撇嘴（觉得理科生古板），却只能接受。第一次讨论，该怎么推进？"
            ]
            options = [
                "直接争论：陈叙想拆诗歌意象，林微想保诗歌美感（原剧情）",
                "找中立学长：请文学社+科技社联合学长调解（新分支）",
                "各自试做：陈叙先出VR demo，林微先写诗歌解析（新分支）"
            ]
            tip = "选择推进方式，开启合作之路"
            return title, texts, options, tip

        # 锚点2：诗集乌龙（3个分支，因锚点1选择产生差异，误会升级）
        elif anchor == 2:
            title = "第二章：匿名诗集的乌龙"
            # 分支2-1：锚点1选「找中立学长」→ 轻度误会
            if "找中立学长" in choices:
                texts = [
                    "陈叙用代码做了藏头诗诗集（想示好），手一抖误发技术群——群友调侃「理工大神变浪漫」，还转发到校园论坛。",
                    "林微刷到论坛时，突然想起学长说的：「陈叙写代码会把在意的人名字当变量」。",
                    "她点开诗集代码，果然看到变量名是「LinWei_Poem」，但还是有点生气：「用代码写的诗，总觉得少点温度」。",
                    "陈叙察觉林微冷淡，偷偷把诗集打印稿夹进她的图书馆抽屉，附便签：「想好好合作，demo里的月光按你说的做了」。"
                ]
                options = [
                    "直接找陈叙问：「变量名是我名字？但代码写诗太冰冷了吧」（轻度冲突）",
                    "先读打印稿：发现每首诗都标了「适合VR场景：静夜思-月光」，默默记在笔记本上"
                ]
                tip = "你的选择会影响误会化解速度"

            # 分支2-2：锚点1选「各自试做」→ 中度误会（反转伏笔）
            elif "各自试做" in choices:
                texts = [
                    "陈叙用代码做了藏头诗诗集（想示好），手一抖误发技术群——群友恶搞改编后发论坛，标题标「代码嘲讽文学」。",
                    "林微先刷到改编版，气得差点删页面，但突然想起陈叙的VR demo：里面「床前明月」的光影，和自己写的解析一模一样。",
                    "后来在图书馆抽屉发现原版打印稿，便签写着「demo里的月光，是按你说的褶皱效果做的」。"
                ]
                options = [
                    "假装没看见：继续冷处理，等陈叙主动解释（加深误会）",
                    "回赠小纸条：在打印稿上写「月光效果很好，但诗集能不能手写一句？」（缓解误会）"
                ]
                tip = "注意细节里的心意哦"

            # 分支2-3：锚点1选「直接争论」→ 深度误会（原剧情）
            else:
                texts = [
                    "陈叙用代码做了藏头诗诗集（想示好），手一抖误发技术群——群友转发论坛，还加了「代码嘲讽文学」的标签。",
                    "林微刷到后气得发抖：「之前拆诗歌意象，现在又用代码生成假诗！」决定减少和陈叙交流。",
                    "陈叙察觉冷淡，把打印稿夹进林微抽屉，附便签：「诗集是给你的，想好好合作」。",
                    "林微看到后更生气：「现在才装好人？」把打印稿塞回抽屉深处。"
                ]
                options = [
                    "找室友吐槽：越说越气，室友建议「下次讨论故意迟到」（激化矛盾）",
                    "翻陈叙旧项目：想找「嘲讽文学」的证据，却看到他之前做的「老人诗歌助记VR」（反转伏笔）"
                ]
                tip = "误会正在升级，你的选择很关键"

            return title, texts, options, tip

        # 锚点3：雨夜机房（所有分支汇聚，第一次反转：误会破冰）
        elif anchor == 3:
            title = "第三章：雨夜机房的意外共鸣"
            texts = [
                "文化节 deadline 越来越近，陈叙的VR程序突然崩溃——屏幕满是乱码，他急得额头冒汗，手指按键盘的力度都在发抖。",
                "窗外突然下起暴雨，机房门被推开：林微抱着一盒牛奶冲进来，头发湿了几缕，裤脚也沾了泥点。"
            ]
            # 加入记忆细节（感情细腻度）
            if "知道陈叙爱喝无糖牛奶" in memories:
                texts.append("她把牛奶放在桌上：「上次学长说你怕甜影响代码思路，特意买了无糖的」。")
            if "看过陈叙旧项目" in memories:
                texts.append("林微还掏出笔记本：「我翻了你之前的项目，那个错误捕获逻辑或许能修现在的bug！」")
            texts.extend([
                "两人凑在电脑前查代码，陈叙不小心碰倒牛奶——白色液体洒在林微的笔记本上。",
                "他慌忙抽纸巾擦拭，却看到笔记本上抄着自己诗集的句子，旁边用荧光笔写着：「其实月光代码很浪漫」。",
                "陈叙的心跳突然变快，声音有点发紧：「诗集是我写给你的...我怕你觉得我古板，才用代码做的」。",
                "林微红着脸低头：「我...我早就发现抽屉里的打印稿是你的...」"
            ])
            options = ["继续推进剧情，进入感情升温阶段"]
            tip = "误会终于破冰，按按钮继续"
            return title, texts, options, tip

        # 锚点4：出国名额（第二次反转：互相牺牲）
        elif anchor == 4:
            title = "第四章：出国名额的秘密退让"
            texts = [
                "学校突然公布硅谷交换学习名额——这是陈叙一直向往的机会，他的「古诗VR」项目帮他顺利入选。",
                "可开心没持续多久，陈叙从林微室友那得知：林微妈妈突然重病，不仅需要大笔治疗费，还得有人陪护。"
            ]
            # 分支差异：不同选择对应不同化解方式
            if "林微帮陈叙补材料" in choices:
                texts.extend([
                    "陈叙偷偷改了申请材料——故意在技术评估栏填错关键数据，想放弃名额陪林微。",
                    "可他没想到，林微早就找导师要了申请模板，帮他补全了所有信息：「你以为只有你会牺牲？」",
                    "陈叙愣住：「可你妈妈需要人陪...」林微笑着拍他的肩：「导师帮我申请了远程陪护补贴，你去硅谷，我们每天视频查代码！」"
                ])
                options = [
                    "陈叙接受：带林微的诗集去硅谷，每天发代码日记（原剧情）",
                    "一起申请：导师说可以加一个「跨文化诗歌VR」名额，两人一起去（新分支）"
                ]
                tip = "选择出国方式，影响后续跨洋剧情"
            else:
                texts.extend([
                    "陈叙偷偷改了申请材料——故意填错技术评估，想放弃名额。这件事还是被林微发现了。",
                    "她找到陈叙，眼睛有点红：「你放弃名额，我就休学——我们是情侣，不是单方面被保护的关系！」",
                    "陈叙的眼眶也热了：「我只是不想你一个人扛...」林微握住他的手：「硅谷的技术能帮更多像我妈妈的人，别放弃」。"
                ])
                options = ["陈叙接受：带林微的诗集去硅谷，每天发代码日记（原剧情）"]
                tip = "感情在牺牲中升温，按按钮继续"

            return title, texts, options, tip

        # 锚点5：跨洋误解（第三次反转：距离考验）
        elif anchor == 5:
            title = "第五章：跨洋屏幕的误会与和解"
            texts = [
                "陈叙在硅谷每天都很充实：白天学前沿技术，晚上发「代码日记」给林微——用简单代码写「今天看到月亮，想起你写的《静夜思》」。",
                "林微留在国内，一边照顾妈妈一边写手写诗集，每周寄给陈叙。可妈妈病情加重，让她情绪越来越低落。"
            ]
            # 分支差异：是否一起去硅谷
            if "一起去硅谷" in choices:
                texts.extend([
                    "其实林微也在硅谷（陪妈妈做海外治疗），一次视频时，她看到陈叙实验室有个女生帮他调整仪器。",
                    "林微突然挂断电话——不安像潮水涌上来。第二天她直接去实验室，却看到女生正在整理「诗歌VR海外版」材料，旁边放着她的诗集。",
                    "女生笑着说：「陈叙每天都跟我夸你，说你的诗是VR最好的文案」。"
                ])
                options = ["林微抱陈叙：「我不该不相信你...」（化解误会）"]
                tip = "距离没冲淡爱意，按按钮继续"
            else:
                texts.extend([
                    "一次视频通话，陈叙实验室的女助理帮他调整仪器——这个画面正好被林微看到。",
                    "她本就情绪低落，瞬间胡思乱想，下意识挂断电话，泪水忍不住掉下来。",
                    "陈叙发消息不回、打电话不接，以为林微变心；林微觉得陈叙不坦诚，两人陷入冷战。",
                    "一周后，林微收到陈叙的包裹：VR眼镜+一封信。戴上眼镜，眼前是他们的校园——代码拼成的梧桐叶飘下来，每片叶子上是代码日记的日期，最后拼成：「我每天算回国的日子」。"
                ])
                options = ["林微哭着拨通电话：「对不起...我不该误会你...」（化解误会）"]
                tip = "误会终于解开，按按钮进入毕业季"

            return title, texts, options, tip

        # 锚点6：毕业结局（所有分支凝聚，最终反转）
        elif anchor == 6:
            title = "第六章：梧桐树下的双向奔赴"
            texts = [
                "毕业答辩现场，陈叙穿着整洁的西装，展示「诗歌意象的算法重构」论文——所有案例都是林微的诗。",
                "演示最后，他按了个快捷键：屏幕上的代码突然化作诗句，飞舞着拼成初遇时的梧桐场景（VR动画）。",
                "林微坐在台下，突然发现梧桐叶上的数字——是他们每次化解误会的日期：第一次争论的那天、雨夜机房的那天、跨洋和解的那天..."
            ]
            # 呼应分支细节（凝聚但有差异）
            if "找中立学长" in choices:
                texts.append("动画里还跳出学长的卡通形象：「早就说你们俩合适！」全场都笑了。")
            if "林微帮陈叙补材料" in choices:
                texts.append("林微的答辩后记里写：「有人把牺牲藏在代码里，有人把支持藏在材料里——我们是彼此的底气」。")
            texts.extend([
                "毕业晚会后，两人回到初遇的梧桐树下。晚风卷起地上的诗稿和代码纸，缠在一起飘向夕阳。",
                "陈叙从口袋里拿出3D打印的梧桐叶戒指，内侧刻着第一次合作项目的代码行数：「要不要一起把代码写成一辈子的诗？」",
                "林微笑着伸出手，指尖划过树叶纹路：「其实当年诗集的变量名，我第一天就发现了——只是想等你亲口说」。",
                "戒指戴上的瞬间，两人紧紧相拥。他们的爱情，是诗歌与代码的双向奔赴，是错位时光里始终同行的温暖。"
            ])
            options = ["重新开始游戏（可选）"]
            tip = "故事圆满结局，感谢体验！"
            return title, texts, options, tip

        # 默认返回锚点1（防止异常）
        else:
            return StoryText.get_anchor_content()


# ---------------------- 4. 核心交互逻辑（Streamlit按钮驱动剧情流转） ----------------------
def render_story() -> None:
    """渲染当前锚点的剧情与交互按钮"""
    # 初始化剧情状态
    init_story_state()
    state = get_state()

    # 获取当前锚点的内容
    title, texts, options, tip = StoryText.get_anchor_content()

    # 1. 显示剧情标题
    st.markdown(f'<div class="story-title">{title}</div>', unsafe_allow_html=True)

    # 2. 显示剧情文本（分行渲染，手机端易读）
    for text in texts:
        st.write(text)

    # 3. 显示分支选择按钮（根据锚点动态生成）
    col1, col2, col3 = st.columns(1)  # 手机端单列显示，点击更方便
    with col1:
        for idx, option in enumerate(options):
            # 按钮点击事件：更新状态+刷新剧情
            if st.button(option, key=f"option_{idx}_{state['anchor']}"):
                # 添加选择记录
                add_choice(option)

                # 根据锚点更新状态（控制剧情流转）
                if state["anchor"] == 1:
                    # 锚点1→锚点2：记录记忆点与误会等级
                    if "找中立学长" in option:
                        add_memory("知道陈叙爱喝无糖牛奶")
                        update_misunderstanding(1)
                    elif "各自试做" in option:
                        add_memory("看过陈叙旧项目")
                        update_misunderstanding(1)
                    else:
                        update_misunderstanding(2)
                    update_state("anchor", 2)  # 跳转到锚点2

                elif state["anchor"] == 2:
                    # 锚点2→锚点3：根据选择更新记忆/误会
                    if "回赠小纸条" in option:
                        add_choice("林微帮陈叙补材料")
                        update_misunderstanding(0)
                    if "翻陈叙旧项目" in option:
                        add_memory("看过陈叙旧项目")
                    update_state("anchor", 3)  # 跳转到锚点3

                elif state["anchor"] == 3:
                    # 锚点3→锚点4：感情升温，进入下主线
                    update_state("anchor", 4)

                elif state["anchor"] == 4:
                    # 锚点4→锚点5：记录出国选择
                    if "一起申请" in option:
                        add_choice("一起去硅谷")
                    update_state("anchor", 5)

                elif state["anchor"] == 5:
                    # 锚点5→锚点6：化解误会，进入结局
                    update_state("anchor", 6)

                elif state["anchor"] == 6:
                    # 结局→重置游戏（可选）
                    st.session_state.pop("story_state")  # 清除状态
                    st.rerun()  # 刷新页面

                # 刷新页面，显示新锚点内容
                st.rerun()

    # 4. 显示操作提示
    st.markdown(f'<div class="tip-text">{tip}</div>', unsafe_allow_html=True)


# ---------------------- 5. 启动游戏 ----------------------
if __name__ == "__main__":
    render_story()