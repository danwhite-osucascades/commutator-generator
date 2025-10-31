import pycuber as pc
from enum import Enum
from collections import Counter
import json


with open("letter_scheme.json") as f:
    raw = json.load(f)

CORNER_LETTERS = {
        "".join(sorted(k)): v for k, v in raw["corners"].items()
    }

CORNER_BUFFER = raw["cornerBuffer"]

class Cube(pc.Cube):
    def __init__(self):
        super().__init__()
        self.children
        self.solved = pc.Cube()
        self.corner_buffer = CORNER_BUFFER

    def get_comm(self):
        corner = self.__getitem__(self.corner_buffer)
        solved_corner = self.solved.__getitem__(self.corner_buffer)

        if (self.compare_colors(corner, solved_corner)):
            # print("No Buffer Engagement")
            return None

        piece, buffer = self.get_next_piece(corner, "U")
        letter1 = self.get_corner_letter(piece, buffer)

        piece2, buffer2 = self.get_next_piece(piece, buffer)
        letter2 = self.get_corner_letter(piece2, buffer2)
        if (not letter1 or not letter2):
            return None
        return letter1 + letter2
    
    def get_next_piece(self, cubie, sticker):

        cubie_dict = self.get_piece_dict(cubie)
        color = self.get_color_from_face(cubie, sticker)
        for solved_cubie in self.solved.children:
            solved_cubie_dict = self.get_piece_dict(solved_cubie)
            if len(cubie_dict.keys()) == len(solved_cubie_dict.keys()):
                colors1 = list(cubie_dict.values())
                colors2 = list(solved_cubie_dict.values())
                if Counter(colors1) == Counter(colors2):
                    new_location = solved_cubie.location
                    new_cubie = self.__getitem__(new_location)
                    new_sticker = self.get_face_from_color(solved_cubie, color)
                    return new_cubie, new_sticker

    def get_color_from_face(self, cubie, face):
        dict_ = dict(cubie)
        return dict_[face].colour
    
    def get_face_from_color(self, cubie, color):
        dict_ = dict(cubie)
        for key, value in dict_.items():
            if value.colour == color:
                return key
        return None

    def get_piece_dict(self, cubie):
        dict_ = {}

        for key,value in dict(cubie).items():
            dict_[key] = value.colour

        return dict_
    
    def is_comm(self):
        return len(self.compare_children()) == 3

    def compare_children(self):
        mismatched = []
        for child in self.children:
            solved_child = self.solved.__getitem__(child.location)
            if solved_child != child:
                mismatched.append(child)

        return mismatched

    def copy(self):
        # create a base copy
        new_cube = super().copy()
        # turn it into your subclass without calling __init__
        new_cube = self.__class__.__new__(self.__class__)
        # copy children while preserving container type
        new_cube.children = type(self.children)(c.copy() for c in self.children)
        # copy solved cube
        new_cube.solved = self.solved.copy()
        # copy custom attributes
        new_cube.corner_buffer = self.corner_buffer
        return new_cube
            
    @staticmethod                
    def compare_colors(cubie1, cubie2):
        colors1 = list(dict(cubie1).values())
        colors2 = list(dict(cubie2).values())
        return Counter(colors1) == Counter(colors2)

    @staticmethod
    def get_corner_letter(cubie, face):
        key = "".join(sorted(cubie.location)) 
        try:
            return CORNER_LETTERS[key][face]
        except KeyError:
            raise ValueError(f"No letter defined for cubie {cubie.location} on face {face}")


class Buffer():
    def __init__(self, colors):
        self.sticker = colors[0]
        self.colors = colors


class Layer(Enum):
    U = "U"
    R = "R"
    F = "F"
    D = "D"
    L = "L"
    B = "B"

    def __str__(self):
        return self.value
    
    def opp(self):
        if self is Layer.U:
            return Layer.D
        if self is Layer.D:
            return Layer.U
        if self is Layer.R:
            return Layer.L
        if self is Layer.L:
            return Layer.R
        if self is Layer.F:
            return Layer.B
        if self is Layer.B:
            return Layer.F


class Rotation(Enum):
    CW = ""
    CCW = "'"
    HALF ="2"

    def __str__(self):
        return self.value
    
    def opp(self):
        if self is Rotation.CW:
            return Rotation.CCW
        if self is Rotation.CCW:
            return Rotation.CW
        return Rotation.HALF

class Turn:
    def __init__(self, side: Layer, rot: Rotation):
        self.side = side
        self.rot = rot
    def get_opposite(self):
        return Turn(self.side, self.rot.opp())
    def __str__(self):
        return f"{self.side}{self.rot}"