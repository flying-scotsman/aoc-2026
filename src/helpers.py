def get_input(filename: str):
    with open(filename) as file:
        return [line.rstrip() for line in file]

class Grid():
    def __init__(self, grid=[]):
        self._grid = grid

    def __getitem__(self, position):
        if isinstance(position, tuple):
            try:
                # Remember that -1 means last element in Python! 
                return self._grid[position[0]][position[1]]
            except IndexError:
                if isinstance(self._grid[0][0], str):
                    return ''
                return -1
        # Otherwise the user gets a row
        return self._grid[position]

    def __setitem__(self, position, value):
        self._grid[position[0]][position[1]] = value

    def __len__(self):
        return len(self._grid)

    @property
    def num_rows(self):
        return len(self._grid)

    @property
    def num_cols(self):
        return len(self._grid[0]) if self.num_rows else 0

    @classmethod
    def from_filename(cls, filename: str, typecast=str):
        input = get_input(filename)
        return cls([[typecast(i) for i in l] for l in input])

    @classmethod
    def from_dims(cls, dims=(0,0), default_value='.'):
        return cls([dims[1] * [default_value] for _ in range(dims[0])])

    def get_column(self, col_idx):
        if col_idx < 0 or col_idx >= self.num_cols:
            raise RuntimeError(f'Column index {col_idx} outside range!')
        column = []
        for r in range(self.num_rows):
            column.append(self._grid[r][col_idx])
        return column