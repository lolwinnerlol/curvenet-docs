# ส่งริกและส่งออกไฟล์

## เก็บงาน knot ก่อนส่ง {#tidy}

- **ชื่อ:** **Pose > Names > Rename Knots by Position** ตั้งชื่อ knot ตามตำแหน่ง เช่น "Upper 2.L", "Corner.R"
  นับจากกลางออกไปด้านข้าง ต่อจากชื่อของเมช
- **กล่อง Curvenet Knot** (**Properties > Bone** เมื่อ bone ที่ active เป็น bone ของ knot):
  **Bone Color** (แถบสีของ Blender และสีกำหนดเองสามสีเมื่อเลือก Custom), **Wire Width**, ชื่อของ knot และ **Hide**
  - การเปลี่ยนมีผลกับทุก knot ที่เลือก ส่วนชื่อมีผลกับ knot ที่ active ตัวเดียว
  - ทุกการเปลี่ยนเป็น undo หนึ่งขั้น
  - ++alt++ และ Copy to Selected ของ Blender ในแผงอื่นจะข้าม knot (bone ของมันอยู่ใน collection "CN Data" ที่ซ่อนไว้) ให้ใช้กล่องนี้
  - ชนิดของ knot ไม่อยู่ในกล่องนี้ มันเป็นของเน็ต ตั้งใน Edit Mode ด้วย ++v++

## ก่อนส่งริกออก {#before}

- **ดู Meshes:** ทุกเมชควรเป็น **Bound** ไม่มี **Changed since Bind** และ **Armature > Curvenet > Problems** ว่าง
- **เซฟ ปิด เปิดใหม่ แล้วเลื่อนไทม์ไลน์:** หน้าเล่นเหมือนเดิมทุกเฟรม
  ชั้น Curvenet อยู่ในไฟล์ ไม่ต้องใช้ส่วนเสริมในการเล่น
- **ริกกับหน้าอยู่ใต้ collection เดียวกัน** ช็อตที่ลิงก์ collection ของตัวละครจะได้ทั้ง knot และหน้า
- **หลังอัปเดตโมเดล:** เมชที่เปลี่ยนขึ้น **Changed since Bind** ไบนด์ใหม่ แล้ว knot จะกลับไปอยู่ที่เดิมพร้อมชื่อและคีย์

## ตัวละครที่ลิงก์หรือ override {#linked}

ในช็อต ตัวละครถูกลิงก์และ override เมชของมันขึ้นเป็น **Linked (...)**

- **ใช้ไม่ได้ในช็อต** (เป็นสีเทาหรือถูกปฏิเสธพร้อมเหตุผล): Bind, Unbind, Rename by Position, Fix Order, การวาด
  ให้ทำในไฟล์ของตัวละครเอง
- **Hide (++h++) และ Knot Color** เก็บไว้บน pose bone การ override ของช็อตจึงเก็บไว้ได้
- การย้าย knot ไป bone collection อื่นอยู่ได้แค่ในรอบการทำงานนั้น (Blender ไม่เก็บการเปลี่ยน bone ที่ลิงก์มา)
- กล่อง Curvenet Knot ในแท็บ Bone ถูกปิดและบอกเหตุผล
- ช่อง **Curvenet** ใน Overlays override ได้ จึงเปิดปิดในช็อตได้
- **Pose > Curvenet > Repair Curvenet Keys** (แสดงเฉพาะบนริกที่ลิงก์มา) ซ่อมคีย์ของช็อตให้ตามชื่อ knot ที่เปลี่ยนในไฟล์ริก

### ช็อตที่ลิงก์มาแค่ armature {#armature-only}

ถ้าลิงก์แค่ object ริก (**File > Link > Object**) ไม่ได้ลิงก์ collection ของตัวละคร knot ยังอยู่ เพราะมันเป็น bone
มันแสดง โพส และคีย์ได้จาก bone และไม่ขยับอะไร เพราะไม่มีหน้า

- บรรทัดของเน็ตขึ้นว่า "Curvenet: N knots, no face in this scene"
- **Test Poses** และ **Bake to Shape Keys** เป็นสีเทาและบอกเหตุผล
- จะเอาหน้ามาด้วย ให้ลิงก์ collection ของตัวละคร (ริกและหน้า)

## ส่งออกไป Houdini และ Unreal {#export}

หน้าต้องออกจาก Blender เป็นตำแหน่งจุดสุดท้ายในทุกเฟรม **Alembic** และ **USD** ทำได้ **FBX ไม่ได้**

| รายการ | ค่าที่ตั้งให้ | ใช้กับ |
| --- | --- | --- |
| **File > Export > Alembic for Curvenet (.abc)** | ประเมินแบบ Render, ช่วงเฟรมของฉาก | Houdini; Unreal เป็น Geometry Cache |
| **File > Export > Universal Scene Description for Curvenet (.usd\*)** | ประเมินแบบ Render, เปิดแอนิเมชัน, **ปิด Armatures**, **ปิด Shape Keys** | Houdini (Solaris) |

แต่ละรายการเปิดหน้าต่างส่งออกของ Blender เองโดยตั้งค่าเหล่านี้ไว้ให้ ค่าอื่นเปลี่ยนได้ตามต้องการ
ก่อนเปิดหน้าต่าง ถ้ามีหน้าที่การไบนด์เปลี่ยน bone ของ knot หาย หรือชั้นอยู่ผิดที่ จะมีข้อความบอกพร้อมปุ่ม **Export Anyway**

!!! warning "ทำไม USD ต้องปิดทั้งสองอย่าง"
    ถ้าเปิด **Armatures** Blender จะเขียนหน้าเป็นสกินบนโครงกระดูก และชั้น Curvenet ที่อยู่หลัง Armature modifier จะหายไป
    ถ้าเปิด **Shape Keys** มันจะเขียน blend shape แทนตำแหน่งจุดสุดท้าย

!!! note "FBX"
    FBX เก็บชั้น Curvenet ไม่ได้ **Pose > Curvenet > Bake to Shape Keys** ทำสำเนาหน้าที่มี shape key หนึ่งตัวต่อเฟรม
    สำหรับเครื่องมือที่ต้องการ แต่ด้วยค่าเริ่มต้นของ FBX ใน Blender แอนิเมชันที่ bake แล้วจะหาย จึงไม่ใช่เส้นทางที่รองรับ
    Bake to Shape Keys bake หน้าและทุกวัตถุที่มีชั้น (แต่ละชิ้นได้ชื่อ `<object>_baked`)
