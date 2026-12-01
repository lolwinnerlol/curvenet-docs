# ขยับ มิเรอร์ และคีย์

## ขยับ {#move}

- **ลาก** knot หรือกด ++g++ / ++r++ / ++s++
  - ++x++ / ++y++ / ++z++ ล็อกแกน (กดซ้ำเพื่อใช้แกนของ knot เอง: X ตามเส้นโค้ง, Z ออกจากหน้า)
  - ++shift+x++ / ++shift+y++ / ++shift+z++ ล็อกระนาบ พิมพ์ตัวเลขได้ ++shift++ ขยับช้าลง
  - ++esc++ หรือคลิกขวา ยกเลิก
- **Proportional editing** (++o++, ลูกกลิ้งเมาส์ปรับขนาด วัดตามเส้นโค้ง), Snap และ ++shift+s++ (พายของ snap) ใช้ได้เหมือนกับ bone
  ++r++ และ ++s++ ทำตาม **Pivot Point** ของ Blender
- Proportional editing คีย์เฉพาะ knot ที่ขยับจริงจนมองเห็น knot ที่ขอบวงซึ่งขยับน้อยมากจะกลับที่เดิมและไม่ได้คีย์
- ++alt+g++ / ++alt+r++ / ++alt+s++ ล้าง; ++shift+e++ breakdown, ++ctrl+e++ push, ++alt+e++ relax,
  ++shift+alt+e++ blend to neighbour เหมือน pose slider ของ Blender
- **แม่กุญแจ** ของ knot (ในแผง Curvenet Knot) ล็อกแชนเนลนั้นไว้

### Tangent handle {#tangents}

- **ลาก tangent handle** ของ knot ที่เลือก เพื่อดัดเส้นโค้งตรงนั้น
  ปลายของมันเป็นจุดสีเหลืองขอบดำ ขนาดเท่าเดิมไม่ว่า knot จะใหญ่แค่ไหน และวาดทับ gizmo ขยับและหมุน
- กดตรงไหนก็ได้บน **เส้น** ของ handle ไม่ต้องโดนจุดพอดี (แต่ภายในวงเลือกของ knot ยังเป็นของ knot) handle ชนะ gizmo
- **handle ตาม knot ที่ขยับ:** ระหว่างลาก handle ของ knot และของ knot ข้าง ๆ ที่โพสอยู่จะหมุนตามเส้นโค้ง
  (knot แบบ Sharp: handle แต่ละข้างตามเพื่อนบ้านของมันเอง)
- **Smooth Tangents** (คลิกขวาหรือ ++w++ เมื่อเลือก knot) จัด handle ของ knot ที่เลือกให้ตรงตามเส้นโค้งอีกครั้ง
  ++f9++ ปรับ **Factor**

!!! screenshot "ภาพที่ต้องถ่าย: tangent handle"
    Pose Mode: knot มุมปากที่ถูกเลือก แสดง tangent handle สีเหลืองขอบดำทั้งสองข้าง และ gizmo หมุน
    <!-- SCREENSHOT: images/pose-handles.png -->

## มิเรอร์ {#mirror}

- **X-Mirror** ของริก (รูปผีเสื้อที่หัว Pose Mode) คือ Symmetry: knot คู่ตามแบบมิเรอร์
  tangent ของ knot บนเส้นกลางก็ตามด้วย
- **หัวที่หันอยู่:** คู่ถูกมิเรอร์ในกรอบของท่าโพส การขยับ หมุน ย่อขยาย tangent handle, Paste Flipped และ Mirror
  ลงที่ตำแหน่งมิเรอร์ของท่าโพส แม้หัวจะหันหรือเอียง
- ++ctrl+c++, ++ctrl+v++, ++shift+ctrl+v++ คัดลอก วาง และวางแบบกลับด้านไปที่คู่
- มิเรอร์ข้ามกลางของริก (X = 0 ของริก) เหมือน bone คู่คือคู่ที่จดไว้ตอนวาดเน็ต (หรือหาจากตำแหน่ง)
  จึงจับคู่ได้บนหน้าที่ไม่สมมาตรเป๊ะ

## knot กับ bone พร้อมกัน {#with-bones}

เมื่อเลือก knot **และ** bone จริง (ตัวควบคุม กราม) ปุ่มทำกับทั้งสองอย่าง ถ้าเลือกแค่ knot ไม่มีอะไรต่างไป

- ++alt+g++ / ++alt+r++ / ++alt+s++, ++i++, ++alt+i++, ++h++, ++alt+h++, ++ctrl+c++, ++ctrl+v++, ++shift+ctrl+v++:
  knot ได้ผลก่อน แล้ว Blender ทำกับ bone ที่เลือก ++ctrl+z++ ครั้งเดียวคืนทั้งสอง
- ++g++ / ++r++ / ++s++: Blender ขยับ bone และ knot ตามการขยับเดียวกันทุกขั้น
  ถ้า Symmetry เปิด คู่ตามแบบมิเรอร์ แม่กุญแจยังมีผล ++esc++ หรือคลิกขวาคืนทั้งสอง (knot ตามมาหลังเล็กน้อย)
- การย่อขยายตามได้ตรงเมื่อเท่ากันทุกแกน และประมาณเอาในกรณีอื่น
- **K** คือเมนู keying set ของ Blender ++w++ / คลิกขวา เปิดเมนู pose ของ Blender ซึ่งมีเมนูย่อย **Curvenet**

## คีย์ {#key}

- ++i++ คีย์ knot ที่เลือกตามการตั้งค่าคีย์ของคุณ (ใช้ keying set ที่ active ของฉากถ้ามี)
- ++alt+i++ ลบคีย์ของเฟรมนี้ ++k++ เปิดเมนูคีย์
- **Auto Keying** คีย์สิ่งที่ขยับ รวมถึงใต้ Whole Character และ keying set อื่นที่มากับ Blender
- undo เป็นของ Blender: ++ctrl+z++ คืนการลาก การคีย์ การวาง อย่างละหนึ่งขั้น

## เมนูของ knot (คลิกขวาหรือ ++w++ เมื่อเลือก knot) {#knot-menu}

เมนูคลิกขวาคือเมนู pose ของ Blender ที่มีเมนูย่อย **Curvenet** หนึ่งอัน
เมื่อเลือก knot เมนูย่อยเริ่มด้วยรายการของ knot ซึ่งเป็นแถวเดียวกับเมนูคลิกขวาของ Pose ใน Blender แต่ทำกับ knot:

**Insert Keyframe**, **Insert Keyframe with Keying Set**; **Copy Pose**, **Paste Pose**, **Paste X-Flipped Pose**;
**Rename Active Knot...**; **Push**, **Relax**, **Breakdown**, **Blend to Neighbour**; **Calculate Knot Paths**, **Clear Knot Paths**;
**Hide Selected**, **Reveal Hidden**; **Clear Transform**; แล้วตามด้วย **Smooth Tangents**, **Record Driven Pose**, **Clear Driven Pose**

ที่เหลืออยู่ในที่เดียวกับของ bone: ลบคีย์ (++alt+i++), Batch Rename (++ctrl+f2++), Hide Unselected (++shift+h++),
Select Loop และ Selection Sets ในเมนู **Select** และ ++f3++ ค้นเจอทุกคำสั่ง

## Pose library ของ Blender {#pose-library}

เลือก knot แล้วใช้ **Pose > Create Pose Asset** (หรือปุ่ม **+** ของ Asset Shelf)
pose asset จะเก็บ knot และ tangent handle ของมัน ในไฟล์ที่เปิดอยู่หรือในคลังของทีม

- คลิกโพสใน **Asset Shelf** เพื่อใส่กับ knot ที่เลือก (ไม่ได้เลือกอะไร: ใส่กับทุก knot ที่โพสมี)
- ลากเพื่อผสม knot จะไปถึงที่เมื่อปล่อยเมาส์ ++ctrl+z++ ครั้งเดียวคืน
- knot กับ bone เลือกได้ทีละชนิด โพสที่มีทั้งสองอย่างให้สร้างตอนไม่ได้เลือกอะไร
- **Modify Pose Asset** ยังข้าม knot: ให้สร้างโพสใหม่แทน

## สีและความหนาเส้นของ knot หลายตัว {#color}

เลือก knot แล้วเปิด **Properties > Bone** เมื่อ knot เป็น bone ที่ active จะมีกล่อง **Curvenet Knot**:
**Bone Color**, **Wire Width**, ชื่อของ knot และ **Hide**
การเปลี่ยนมีผลกับทุก knot ที่เลือก ส่วนชื่อมีผลกับ knot ที่ active ตัวเดียว
(++alt++ และ Copy to Selected ของ Blender จะข้าม knot ให้ใช้กล่องนี้)

## Knot Paths {#paths}

**Pose > Motion Paths** (**Calculate**, **Update**, **Clear Knot Paths** อยู่ใต้ของ Blender)
หรือ **Calculate / Clear Knot Paths** ในเมนูของ knot ทำงานเหมือน motion path ของ bone

knot ที่เลือกแต่ละตัว (ทุกตัวถ้าไม่ได้เลือก) ถูกเก็บตัวอย่างตามช่วง preview หรือช่วงเฟรมของฉาก
วาดเป็นจุดทุกเฟรมและทำเครื่องหมายเฟรมที่มีคีย์ เซฟไปกับไฟล์

## เรื่องที่ควรรู้ {#good-to-know}

- **Armature > Rest Position** แสดงหน้าที่ไม่มี knot ขยับ เหมือนกับ bone
- bone ที่ขยับหน้า (กราม ตัวควบคุมปาก) ยังทำงานเหมือนเดิม Curvenet ทำงานซ้อนด้านบน
- คิ้ว ขนตา และวัตถุอื่นที่มีชั้น Curvenet ขยับตาม knot เอง แอนิเมเตอร์ไม่ต้องทำอะไร
