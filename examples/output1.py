import cadquery as cq
result = cq.Workplane('XY').circle(20.0).circle(10.0).extrude(15)
show_object(result)
