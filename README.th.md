<p align="center">
  <img src="docs/icon.svg" width="96" height="96" alt="ไอคอน Slice">
</p>

<h1 align="center">Slice</h1>

<p align="center">
  <b>เลิก commit ก้อนเดียวทั้งก้อน</b><br>
  พิมพ์ <i>"git commit and push"</i> แล้วได้ commit แยกตามสิ่งที่คุณสั่ง AI ทีละเรื่อง
</p>

<p align="center">
  <sub>ใช้ได้กับ</sub><br>
  <b>Claude Code</b> · <b>Codex</b> · <b>GitHub Copilot</b> · <b>Cursor</b> · <b>Gemini CLI</b><br>
  <sub>และเอเจนต์ใดก็ตามที่รองรับ <a href="https://agentskills.io">Agent Skills</a></sub>
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="#วิธีทำงาน">วิธีทำงาน</a> ·
  <a href="#ติดตั้ง">ติดตั้ง</a> ·
  <a href="#วิธีใช้">วิธีใช้</a> ·
  <a href="#ควรรู้">ควรรู้</a>
</p>

<p align="center">
  <img src="docs/demo.svg" width="860" alt="ภาพเคลื่อนไหวใน terminal: ไม่มี Slice ได้ commit เดียวชื่อ update files, มี Slice ได้แผน 3 commit แล้ว commit และ push">
</p>

---

## ทำไมต้อง Slice

คุยกับ Claude ไปชั่วโมงหนึ่ง เพิ่มฟีเจอร์ แก้บั๊ก ปรับสไตล์ แล้วสั่ง "commit" ทุกอย่างรวมเป็น commit เดียวชื่อ `update files` รีวิวไม่ได้ ย้อนกลับทีละเรื่องไม่ได้ และเรื่องราวของงานก็หายไป

Slice อ่านบทสนทนาของคุณแทน คำสั่งแต่ละข้อกลายเป็นหนึ่ง commit เรียงตามลำดับที่สั่ง และมีเฉพาะสิ่งที่คำสั่งนั้นแก้

- **ไม่ต้องอธิบาย:** พิมพ์ `git commit and push` พอ
- **ตามแชทของคุณ:** จัดกลุ่มตามสิ่งที่คุณสั่ง ไม่ใช่เดาจากชื่อไฟล์
- **แยกในไฟล์เดียวได้:** ไฟล์ที่ถูกแก้จากสองคำสั่ง จะ stage ทีละ hunk ด้วย `git add -p`
- **จำนวนพอดี:** รวมคำสั่งกับการแก้ typo ของมัน ราว 2-8 commit ต่อเซสชัน
- **คุณอนุมัติก่อน:** เห็นแผนก่อน แล้วตอบครั้งเดียว สั่ง "merge 2 and 3" หรือ "split 1" ได้
- **ปลอดภัย:** ไม่ force push และไม่ stage ไฟล์ลับอย่าง `.env`

## วิธีทำงาน

```mermaid
flowchart LR
    A["คำสั่งของคุณ<br/>ในแชท"] --> B["จับคู่ไฟล์และ<br/>hunk กับคำสั่ง"]
    B --> C["แสดงแผน<br/>เช่น 3 commit"]
    C --> D{"อนุมัติไหม?"}
    D -- "merge / split" --> C
    D -- ใช่ --> E["git add + commit<br/>ตามลำดับ"]
    E --> F["git push"]
```

```text
you    ›  git commit and push

claude ›  1. feat(ui): add dark mode toggle     Header.tsx, theme.css
          2. fix(api): handle empty response    api/client.ts
          3. style: tweak button spacing        Button.tsx

          OK to commit these 3 and push?
```

## ติดตั้ง

Slice เป็น [Agent Skill](https://agentskills.io) มาตรฐาน คือไฟล์ `SKILL.md` เดียวที่มีแค่ `name` กับ `description` ไม่ผูกกับเครื่องมือใด clone ลงโฟลเดอร์สกิลของเอเจนต์ แล้วรีสตาร์ทเอเจนต์

| เอเจนต์ | สถานะ | คำสั่ง |
|---|---|---|
| **Claude Code** | ทดสอบแล้ว | `git clone https://github.com/Pug-03/Slice ~/.claude/skills/slice` |
| **Codex** | น่าจะใช้ได้ ยังไม่ทดสอบ | `git clone https://github.com/Pug-03/Slice ~/.agents/skills/slice` |
| **GitHub Copilot** | น่าจะใช้ได้ ยังไม่ทดสอบ | เหมือน Codex |
| **Cursor** | น่าจะใช้ได้ ยังไม่ทดสอบ | เหมือน Codex |
| **Gemini CLI** | น่าจะใช้ได้ ยังไม่ทดสอบ | เหมือน Codex |

"น่าจะใช้ได้" คือเครื่องมือนั้นระบุว่ารองรับมาตรฐาน `SKILL.md` และอ่านโฟลเดอร์ `~/.agents/skills/` แต่โฟลเดอร์สกิลต่างกันตามเครื่องมือและเวอร์ชัน ถ้าเอเจนต์ไม่โหลด Slice ให้ตรวจว่ามันอ่านสกิลจากโฟลเดอร์ไหน ยินดีรับผลทดสอบและรายงาน

Slice ต้องใช้เอเจนต์ที่เห็นบทสนทนาของคุณและรัน `git` ได้

## วิธีใช้

เมื่อมีงานที่ยังไม่ได้ commit พิมพ์อย่างใดอย่างหนึ่ง:

- `git commit and push`
- `commit`
- `commit รายการแก้`

ถ้าสั่งแค่ commit Slice จะถามก่อน push

## ควรรู้

- **อ่านจากแชท:** ถ้าบทสนทนาถูกสรุปย่อจนประวัติหาย Slice จะถอยไปจัดกลุ่มตาม diff และแจ้งคุณ
- **คำสั่งหลังเขียนทับคำสั่งก่อนได้:** ไฟล์หนึ่ง commit ได้ครั้งเดียวในสถานะสุดท้าย แผนจะบอกว่าไฟล์ไปอยู่ commit ไหน
- **ข้อความ commit เป็นอังกฤษ** แบบ [Conventional Commits](https://www.conventionalcommits.org/)

## สัญญาอนุญาต

[MIT](LICENSE)
