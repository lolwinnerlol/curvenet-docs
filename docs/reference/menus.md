# เมนูทั้งหมด

ชื่อในตารางเขียนตามที่เห็นใน Blender ++f3++ (ค้นหาคำสั่ง) ค้นเจอทุกคำสั่งของ Curvenet

## Object Mode {#object-mode}

| ที่ | รายการ | ทำอะไร |
| --- | --- | --- |
| ++ctrl+p++ และ **Object > Parent** | **With Curvenet** | (ริกที่มีเน็ตเป็น active) ไบนด์เมชที่เลือกซึ่งมี knot แล้วให้เมชอื่นที่เลือกตามเมชที่มันวางทับ |
| ++alt+p++ และ **Object > Parent** | **Clear Curvenet** | เลิกไบนด์เมชที่เลือก และเอาชั้นของวัตถุอื่นออก |
| **Object > Parent** | **Clear Curvenet Layer** | เอาชั้น Curvenet Layer ออกจากวัตถุที่เลือก |

ถ้าริกไม่มีเน็ต ทั้งสองปุ่มเป็นของ Blender ตามปกติ

## Edit Mode ของริก {#edit-mode}

### แถบเครื่องมือ

| รายการ | ทำอะไร |
| --- | --- |
| เครื่องมือ **Curvenet** | วาด เลือก และแก้ knot กับเส้นโค้ง (ดู [ปุ่มลัด](keys.md#edit-mode)) |
| เครื่องมือเลือกและ transform ของ Blender | เลือก ลาก และเลือกแบบกล่องได้ทั้ง knot และ bone |

### Armature > Curvenet (และเมนูคลิกขวาของ Edit Mode)

| รายการ | ทำอะไร |
| --- | --- |
| บรรทัดของเน็ต ("Curvenet: N knots on M meshes") | เปิดเมนู **Meshes**: แถวละเมชพร้อมสถานะ กดแถวเพื่อไบนด์เมชนั้น |
| **Draw Curvenet** | เข้า Edit Mode ของริกและเลือกเครื่องมือ Curvenet |
| **Knot Type** | Auto, Smooth, Sharp ของ knot ที่เลือก (++f9++ เปลี่ยนได้) |
| **Merge Knots** | รวม knot ที่เลือก (++f9++: At Center, At Last) |
| **Break Knots** | แยก knot ที่เลือก |
| **Symmetrize Curvenet** | มิเรอร์ knot ที่เลือกและเส้นระหว่างกันไปอีกฝั่ง |
| **Snap to Hole Edge** | ย้าย knot ที่เลือกไปที่ edge loop รอบรูที่ใกล้ที่สุด (++f9++: Rings) |
| **Auto Merge** | สวิตช์ Auto Merge ของ Blender |
| **Bind** | ไบนด์ทุกเมชที่ยังไม่เป็นปัจจุบัน |
| **Unbind** | เลิกไบนด์ทุกเมชที่ไบนด์อยู่ |
| **Problems** | ทุกปัญหาที่การตรวจพบ พร้อม knot ของมัน กดแถวเพื่อซูมไป |
| **Discard Proposal** | (แสดงเมื่อโหลดข้อเสนอเน็ตไว้) ลบข้อเสนอทั้งหมด หลังยืนยัน |

### เมนู Curvenet Knots (คลิกขวาหรือ ++w++ เมื่อเลือก knot ไม่ได้เลือก bone)

| รายการ | ทำอะไร |
| --- | --- |
| **Subdivide** | เพิ่ม knot กลางเส้นที่เลือก (++f9++: Number of Cuts) |
| **Duplicate** | ทำสำเนา knot ที่เลือกพร้อมเส้น สำเนาตามเมาส์ |
| **Extrude** | knot ใหม่ต่อจากตัวที่ active |
| **Join** | เชื่อม knot สองตัวที่เลือกด้วยเส้นโค้ง |
| **Merge** | รวม knot ที่เลือก |
| **Knot Type** | Auto, Smooth, Sharp |
| **Reset Tangent Handles** | คืน tangent handle ของ knot ที่เลือก |
| **Break Knots** | แยก knot ที่เลือก |
| **Symmetrize** | มิเรอร์ไปอีกฝั่ง |
| **Snap to Hole Edge** | ย้ายไปที่ edge loop รอบรู |
| **Bone Collections** | ย้าย knot ไป bone collection |
| **Delete** | ลบ knot ที่เลือก |

### การตั้งค่าของเครื่องมือ Curvenet (หัววิวพอร์ต หรือแท็บ Tool ในแถบด้านข้าง)

| รายการ | ทำอะไร |
| --- | --- |
| **Auto Merge** | สวิตช์ของ Blender |
| **Bind Settings of <เมช>** | ค่าการไบนด์ของเมชที่ knot ที่ active อยู่: **Binder**, **Pockets**, **Outer Edge**, **Width**, **Bind Shape**, **Distance**, **Follow Smoothing** (ดู [ไบนด์](../rigger/bind.md#settings)) |

## Pose Mode {#pose-mode}

### Pose > Curvenet (และเมนูคลิกขวาของ Pose Mode)

| รายการ | ทำอะไร |
| --- | --- |
| บรรทัดของเน็ต | เปิดเมนู **Meshes** (เหมือนใน Edit Mode) |
| **Test Poses** | ลองหน้ากับชุดโพสและรายงานเป็นประโยคเดียว (ดู [Test Poses](../rigger/check.md#test-poses)) |
| **Bake to Shape Keys** | ทำสำเนาหน้า (และวัตถุที่มีชั้น) ที่มี shape key หนึ่งตัวต่อเฟรม |
| **Record Driven Pose** | เก็บท่าของ knot ที่เลือกไว้ที่ค่าของตัวควบคุม |
| **Clear Driven Pose** | ลบท่าที่ถูกขับ (++f9++: Only This Value) |
| **Bind** / **Unbind** | เหมือนใน Edit Mode |
| **Fix Order** | (แสดงเมื่อ modifier ของเมชอยู่ผิดลำดับ) ย้ายชั้น Curvenet กลับที่ถูก |
| **Repair Curvenet Keys** | (แสดงเฉพาะบนริกที่ลิงก์มา) ซ่อมคีย์ของช็อตตามชื่อ knot ที่เปลี่ยนในไฟล์ริก |

### เมนูอื่นของ Blender ใน Pose Mode

| ที่ | รายการ |
| --- | --- |
| **Select > Curvenet Knots** | All, None, Invert, Select Loop, Active Selection Set |
| **Pose > Motion Paths** | Calculate Knot Paths, Update Knot Paths, Clear Knot Paths |
| **Pose > Names** | Rename Knots by Position |
| **Pose > Constraints** | Record Driven Pose, Clear Driven Pose |
| **View** | Frame Selected Knots |

### เมนูของ knot (คลิกขวาหรือ ++w++ เมื่อเลือก knot)

Insert Keyframe, Insert Keyframe with Keying Set; Copy Pose, Paste Pose, Paste X-Flipped Pose; Rename Active Knot...;
Push, Relax, Breakdown, Blend to Neighbour; Calculate Knot Paths, Clear Knot Paths; Hide Selected, Reveal Hidden;
Clear Transform; Smooth Tangents (++f9++: Factor); Record Driven Pose, Clear Driven Pose

## แผงและช่องตั้งค่า {#panels}

| ที่ | รายการ |
| --- | --- |
| **Overlays > Bones** | ช่อง **Curvenet**: แสดงหรือซ่อน knot ของตัวละครนี้ (เซฟในไฟล์ override ได้ในช็อต) |
| **Properties > Object Data (armature) > Viewport Display** | ช่อง **Curvenet** ตัวเดียวกัน |
| **Properties > Bone** | กล่อง **Curvenet Knot**: Bone Color, Wire Width, ชื่อ, Hide (มีผลกับทุก knot ที่เลือก) |
| แถบด้านข้าง (++n++) > **Item** | แผง **Curvenet Knot**: แชนเนลของ knot ที่ active พร้อมแม่กุญแจ |
| **Properties > Bone Constraints** | constraint "CN <ตัวควบคุม> <Channel>" ของ knot ที่ถูกขับ |

<!-- OWNER: ตำแหน่งของ Copy Diagnostic Report ในรุ่นเบต้า -->

## File {#file}

| ที่ | รายการ | ทำอะไร |
| --- | --- | --- |
| **File > Export** | **Alembic for Curvenet (.abc)** | ส่งออก Alembic ตั้งค่าไว้สำหรับ Curvenet |
| **File > Export** | **Universal Scene Description for Curvenet (.usd\*)** | ส่งออก USD โดยปิด Armatures และ Shape Keys |
| **File > Export** | **Curvenet Proposal (.curvenet.json)** | เขียนเน็ตปัจจุบันเป็นไฟล์ข้อเสนอ (ใช้เป็นแม่แบบได้) |
| **File > Import** | **Curvenet Proposal (.curvenet.json)** | โหลดเน็ตจากไฟล์ข้อเสนอลงบนหน้า ยังไม่ไบนด์ |

## Adjust Last Operation (++f9++) {#f9}

| คำสั่ง | ตัวเลือก |
| --- | --- |
| Snap to Hole Edge | Rings |
| Merge Knots | At Center, At Last |
| Knot Type | Auto, Smooth, Sharp |
| Symmetrize Curvenet | (ไม่มีตัวเลือก ++f9++ ทำซ้ำ) |
| Subdivide | Number of Cuts |
| Smooth Tangents (Pose Mode) | Factor |
| Record Driven Pose | Channel |
| Clear Driven Pose | Only This Value |
