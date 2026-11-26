# M1 会话协议草案（一页版）

## 1. 事件类型与字段

统一信封字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| session_id | string | 会话唯一 ID，服务端创建 |
| seq | int | 同一 session 内单调递增，服务端权威分配 |
| ts | int | 毫秒时间戳 |
| type | string | 事件类型 |
| payload | object | 事件负载 |

事件类型建议：

| type | 方向 | payload 关键字段 |
|---|---|---|
| session.start | C→S | client_id, protocol_version |
| session.ready | S→C | session_id, server_time, last_seq |
| user.speech.partial | C→S | text, confidence |
| user.speech.final | C→S | text, confidence |
| agent.thinking | S→C | turn_id |
| tool.call | S→C | call_id, tool_name, arguments |
| tool.result | C→S | call_id, ok, result/error |
| agent.speech.partial | S→C | turn_id, text |
| agent.speech.final | S→C | turn_id, text |
| interrupt | C→S | reason, target_turn_id |
| error | S→C | code, message, recoverable |
| ping / pong | 双向 | 心跳 |
| session.end | 双向 | reason |

## 2. 状态机

正常路径：

```text
idle → listening → thinking → tool_calling → thinking → speaking → idle