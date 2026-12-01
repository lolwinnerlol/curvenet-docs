# ติดตั้ง

## สิ่งที่ต้องมี

- **Blender 5.1** (รุ่นเบต้านี้ทดสอบบน Blender 5.1)
- **ตัวละครที่มี armature** จะเป็น Auto-Rig Pro, Rigify หรือริกที่ทำเองก็ได้
- **เมชหน้า** ที่ armature นั้นเป็นตัวขยับ (หรือเมชใดก็ได้ที่จะริก)

ริกเกอร์และแอนิเมเตอร์ใช้ **ไฟล์ zip เดียวกัน**

## ติดตั้งจากไฟล์ zip

1. เปิด **Edit > Preferences** แล้วไปที่ **Get Extensions**
2. กดลูกศรเมนูมุมขวาบน (˅) แล้วเลือก **Install from Disk...**
3. เลือกไฟล์ zip ของ Curvenet ที่ได้รับมา **ไม่ต้องแตกไฟล์**
4. ดูว่ามีเครื่องหมายถูกหน้า Curvenet ในรายการ

อีกวิธีหนึ่ง: ลากไฟล์ zip ไปวางในหน้าต่าง Blender แล้วกดยืนยัน

!!! screenshot "ภาพที่ต้องถ่าย: หน้า Get Extensions"
    **Edit > Preferences > Get Extensions** ที่ติดตั้ง Curvenet แล้วและติ๊กเปิดอยู่
    <!-- SCREENSHOT: images/install-prefs.png -->

## หลังติดตั้ง Curvenet อยู่ตรงไหน

Curvenet ไม่มีพาเนลของตัวเอง ทุกอย่างอยู่ในที่ของ Blender:

| ที่ | สิ่งที่อยู่ตรงนั้น |
| --- | --- |
| แถบเครื่องมือ (toolbar) ใน Edit Mode ของริก | เครื่องมือ **Curvenet** สำหรับวาด knot และเส้นโค้ง |
| **Armature > Curvenet** (Edit Mode ของริก) | Draw Curvenet, Knot Type, Merge Knots, Symmetrize Curvenet, Snap to Hole Edge, Bind, Unbind, Problems |
| **Pose > Curvenet** (Pose Mode) | Test Poses, Bake to Shape Keys, Record / Clear Driven Pose, Bind, Unbind |
| ++ctrl+p++ และ ++alt+p++ ใน Object Mode | **With Curvenet** (ไบนด์) และ **Clear Curvenet** (เลิกไบนด์) |
| **Overlays > Bones > Curvenet** | เปิดหรือซ่อน knot ของตัวละครหนึ่งตัว |
| **Properties > Bone** | กล่อง **Curvenet Knot**: สี ความหนาเส้น ชื่อ และ Hide ของ knot |
| **File > Export** | **Alembic for Curvenet** และ **Universal Scene Description for Curvenet** |

รายการครบทุกเมนูอยู่ที่ [เมนูทั้งหมด](reference/menus.md)

## อัปเดต

ติดตั้งไฟล์ zip ใหม่ด้วยวิธีเดิม ตัวละครที่ไบนด์ไว้แล้วยังมีเน็ต knot และคีย์ครบ

!!! tip "หลังอัปเดต"
    ถ้ารุ่นใหม่เปลี่ยนวิธีไบนด์ หน้าที่ไบนด์ไว้จะขึ้นว่า **Changed since Bind** หนึ่งครั้ง
    หน้ายังเล่นแบบเดิมจนกว่าจะกด **Bind** ใหม่ และการไบนด์ใหม่เก็บชื่อและคีย์ของ knot ไว้ครบ

## ถอนการติดตั้ง

เอาเครื่องหมายถูกออก หรือลบ Curvenet ใน **Edit > Preferences > Get Extensions**

ไฟล์งานยังเล่นได้ตามเดิม เพราะการเสียรูปของหน้าบันทึกอยู่ในไฟล์และไม่ต้องใช้ส่วนเสริม
สิ่งที่หายไปคือการคลิกเลือก knot การวาด และการไบนด์
