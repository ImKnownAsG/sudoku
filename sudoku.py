from item import Item

class Square(Item):
    pos = None
    def __init__(self, n = None):
        pos = n

def addRowEdges(grid, sqr):
    row = sqr.pos // 9
    #print(f'row: {row}')
    for i in grid:
        if i.pos // 9  == row:
            if i != sqr and sqr.has(i) == None:
                sqr.append(i)
                #print(f'Added square {i.object()} to the row connections of {sqr.object()}')

def addColEdges(grid, sqr):
    col = sqr.object() % 9
    #print(f'col: {col}')
    for i in grid:
        if i.object() % 9 == col:
            if i != sqr and sqr.has(i) == None:
                sqr.append(i)
                #print(f'Added square {i.object()} to the column connections of {sqr.object()}')

def addQuadEdges(grid, sqr):
    row = sqr.object() // 9
    col = sqr.object() % 9
    rowQuad = row // 3
    colQuad = col // 3
    for i in grid:
        iRow = i.object() // 9
        iCol = i.object() % 9
        iRowQuad = iRow // 3
        iColQuad = iCol // 3
        if rowQuad == iRowQuad and colQuad == iColQuad:
        #if row == iRow and col == iCol:
            #print(f'sqr.object(), row,  col,  rowQuad,  colQuad : {sqr.object()}, {row}, {col}, {rowQuad}, {colQuad}')
            #print(f'i.object(),   iRow, iCol, iRowQuad, iColQuad: {i.object()}, {iRow}, {iCol}, {iRowQuad}, {iColQuad}')
            #print(f'sqr.object(), i.object(), row, iRow, col, iCol, rowQuad, iRowQuad, colQuad, iColQuad: {sqr.object()}, {i.object()}, {row}, {iRow}, {col}, {iCol}, {rowQuad}, {iRowQuad}, {colQuad}, {iColQuad}')
            if i != sqr and sqr.has(i) == None:
                sqr.append(i)
                #print(f'Added square {i.object()} to the quad connections of {sqr.object()}')

grid = Square()
for _ in range(81):
    grid.append(Square(_))
    
grid.forEach(addRowEdges)
grid.forEach(addColEdges)
grid.forEach(addQuadEdges)

for _ in grid:
    for i in _:
        print(i)