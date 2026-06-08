import cadquery as cq
result = cq.Workplane('XY').box(80, 40, 8)
# Four corner holes
for x in [-37.5, 37.5]:
    for y in [-17.5, 17.5]:
        result = result.faces('>Z').workplane().pushPoints([(x, y)]).hole(5)
show_object(result)
