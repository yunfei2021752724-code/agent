# LangChain 对话模型消息类型

这是 LangChain 对话模型里的三种角色（Role），对应一次工具调用流程中的三个参与者：

### HumanMessage

用户说的话。

角色：用户。内容是用户输入的自然语言。每次对话都从一条 HumanMessage 开始。

### AIMessage

模型说的话，或者模型返回的工具调用请求。

角色：AI/模型。表示模型的回复，可能是：

- 直接回答 → content 有文字
- 请求调工具 → tool_calls 有内容

### ToolMessage

工具跑完后的结果。

```
ToolMessage(content="已为你查询到矿物：黄铁矿", tool_call_id="abc123")
```

角色：工具。表示工具执行完了，结果是啥。tool_call_id 用来告诉模型"这是你刚才第 abc123 号请求的结果"。

### 三者关系

```
HumanMessage   →  "帮我查黄铁矿"           (用户发问)
     ↓
AIMessage      →  "好的，我调工具"           (模型决策)
     ↓          tool_calls=[{name:"get_mineral_kinds", args:{mineral:"黄铁矿"}, id:"abc"}]

[执行工具 get_mineral_kinds.invoke({"mineral":"黄铁矿"})]
     ↓
ToolMessage    →  "查询结果：黄铁矿..."      (工具返回)
     ↓          tool_call_id="abc"  ← 对应上面的 id

AIMessage      →  "黄铁矿是一种硫化矿物..."  (模型基于结果最终回答)
```

就是一种对话里三个不同的说话人：用户 → AI → 工具 → AI。
