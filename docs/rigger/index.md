# สำหรับริกเกอร์

Curvenet เป็น **ชั้นหนึ่งของริก** ริกหนึ่งตัวมี **เน็ตเดียว** เหมือนที่มีโครงกระดูกเดียว
วาดเน็ตบนเมชไหนของตัวละครก็ได้ (หน้า เสื้อ คิ้ว) และเมชที่มีเส้นโค้งของตัวเองจะได้การไบนด์ของตัวเอง

knot แต่ละตัวกลายเป็น bone ที่ซ่อนอยู่ในริก (bone collection "CN Data")
หน้าขยับตามเส้นโค้งผ่าน Geometry Nodes modifier ชื่อ **Curvenet** ที่อยู่ถัดจาก Armature modifier

## ลำดับงาน

1. [วาดเน็ต](draw.md) ใน Edit Mode ของริกด้วยเครื่องมือ Curvenet
2. [ไบนด์](bind.md) ด้วย ++ctrl+p++ > **With Curvenet**
3. [ตรวจ](check.md) เครื่องหมายบนเน็ต สถานะของแต่ละเมช และ **Test Poses**
4. แก้เน็ตแล้วไบนด์ใหม่ (knot เก็บชื่อและคีย์ไว้ครบ)
5. ใส่ [คิ้ว ขนตา และวัตถุอื่น](other-objects.md) และ [ท่าที่ขับด้วยตัวควบคุม](driven-poses.md) ถ้าต้องการ
6. [ส่งริกและส่งออกไฟล์](deliver.md)

ถ้าติดปัญหา ดู [เมื่อมีปัญหา](problems.md)

## ก่อนเริ่ม

- **หน้าต้องมี Armature modifier** ที่ชี้ไปที่ริก (Auto-Rig Pro หรือริกของคุณเอง)
  ถ้ายังไม่มี ไม่เป็นไร: ตอนวาด knot แรก Curvenet จะใส่ Armature modifier ชื่อ "Curvenet Rig" ที่ผูกเมชกับริกโดยไม่ขยับอะไร
- **ห้ามมี modifier ที่เปลี่ยนจำนวน vertex อยู่เหนือ Armature modifier** (Subdivision, Mirror, Geometry Nodes ที่สร้างรูปทรง)
  การไบนด์จะไม่ยอมและบอกชื่อ modifier ตัวนั้น ให้ย้ายไปไว้ใต้ Armature หรือ apply ไปเลย
- **อะไรจะขยับได้ ตัดสินจาก object** เหมือน Automatic Weights:
  ส่วนที่ต้องนิ่ง (ลูกตา ฟัน ลิ้น) แยกไว้เป็น object ของตัวเอง
  ภายใน object เดียวกัน ส่วนไหนไม่มี knot วางอยู่ ส่วนนั้นจะไม่ขยับ
- **หน้าที่มีสองริกขยับ** (ริกตัวและริกหน้า): เน็ตจะเป็นของริกที่ Armature modifier อยู่บนสุด
  ให้ Armature ของริกหน้าอยู่บนสุดตอนวาดและไบนด์ (ดู [ปัญหาที่รู้แล้ว](../known-issues.md#bind))

### Corrective Smooth

การไบนด์ใหม่วางชั้น Curvenet ถัดจาก Armature modifier ของริก
Corrective Smooth ที่อยู่ใต้ Armature จึงไปอยู่ใต้ชั้น Curvenet ด้วย และจะเกลี่ยทั้งการขยับของ bone และของ knot

- ถ้าอยากให้เกลี่ยเฉพาะ bone ให้ลาก Corrective Smooth ขึ้นไปไว้เหนือ modifier **Curvenet**
  ลำดับที่เลือกไว้จะคงอยู่ทุกครั้งที่ไบนด์
- ถ้าอยู่ใต้ชั้น Curvenet มันจะทำให้โพสของ knot อ่อนลงด้วย
  (วัดบนหัวทดสอบด้วยค่าเริ่มต้น: การขยับของ knot มุมปากหายไปได้ถึง 62%)
  และจุด knot จะลอยเหนือผิวในโพสแรง ๆ ถ้าโพสดูอ่อนเกินไป ลด Factor หรือ Repeat ลง
- **Test Poses** วัดเฉพาะชั้น Curvenet ไม่รวมการเกลี่ย

## ที่อยู่ของคำสั่งสำหรับริกเกอร์

| อะไร | อยู่ที่ไหน |
| --- | --- |
| วาด | Edit Mode ของริก เครื่องมือ **Curvenet** ในแถบเครื่องมือ |
| คำสั่งที่ทำกับทั้งเน็ต | **Armature > Curvenet** (Edit Mode) และ **Pose > Curvenet** (Pose Mode) รวมถึงเมนูคลิกขวา |
| สถานะของเน็ต แยกทีละเมช | บรรทัดแรกของ **Armature > Curvenet** และ **Pose > Curvenet** (กดแล้วเปิดเมนู **Meshes**) |
| ค่าการไบนด์ของแต่ละเมช | การตั้งค่าของเครื่องมือ Curvenet ในหัววิวพอร์ต หรือแท็บ **Tool** ในแถบด้านข้าง |
| ไบนด์และเลิกไบนด์ | ++ctrl+p++ > **With Curvenet** และ ++alt+p++ > **Clear Curvenet** ใน Object Mode |
| สี ความหนาเส้น ชื่อ และ Hide ของ knot | **Properties > Bone > Curvenet Knot** |
| ส่งออก | **File > Export > Alembic for Curvenet** และ **Universal Scene Description for Curvenet** |

ทุกคำสั่งทำกับ **เน็ตของริกที่ active อยู่**: เลือกริกก่อนเสมอ
