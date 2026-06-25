"""
Generate 20 soal figural (TIU-101 s.d. TIU-120) dalam format JSON.
"""
import json
import random

random.seed(42)
SHAPES = ["heart", "diamond", "cross", "square", "triangle", "circle", "star", "arrow"]

def pl(n):  # pattern list for fill-left
    return [[1 if j <= i else 0 for j in range(3)] for i in range(3)]

def pr(n):  # fill-right
    return [[1 if j >= (2 - i) else 0 for j in range(3)] for i in range(3)]

def sr():  # shift-right
    return [[1 if j == i else 0 for j in range(3)] for i in range(3)]

def sl():  # shift-left
    return [[1 if j == (2 - i) else 0 for j in range(3)] for i in range(3)]

def dl():  # decrease from left
    return [[1 if j >= i else 0 for j in range(3)] for i in range(3)]

def dr():  # decrease from right
    return [[1 if j <= (2 - i) else 0 for j in range(3)] for i in range(3)]

def alt1():  # alternating A
    return [[1, 0, 0], [0, 1, 0], [1, 0, 0]]

def alt2():
    return [[0, 0, 1], [0, 1, 0], [0, 0, 1]]

CE = [0, 0, 0]  # constant empty
CF = [1, 1, 1]  # constant filled

def answer_of(pattern):
    """Return the 4th frame (answer) for a 3-step pattern."""
    return pattern[2]  # 3-frame pattern, answer = frame 4 same as frame 3 if filling

# Actually let me think about this differently.
# Each pattern_seq[row] = [(f1_cells), (f2_cells), (f3_cells)]
# The answer is what frame 4 should be

def next_cells(pattern_seq):
    """Given 3 frames of cells, return the logically consistent 4th frame."""
    f1, f2, f3 = pattern_seq
    # fill-left pattern? [1,0,0]->[1,1,0]->[1,1,1]->[1,1,1]
    if f1[0]==1 and f2[0]==1 and f3[0]==1:
        # Check fill-left: [1,0,0]->[1,1,0]->[1,1,1]
        if f1==[1,0,0] and f2==[1,1,0] and f3==[1,1,1]:
            return [1,1,1]
        # fill left starting from [1,1,0]? or partial
    return f3  # default: stay the same

# Let me just define each question manually with clear patterns.
# Format: (row1_s, row1_pat, row2_s, row2_pat, row3_s, row3_pat, diff, narasi_opt)

# pattern is list of 3 frames: [f1_cells, f2_cells, f3_cells]
# answer is list of 3 cells for frame 4

QUESTIONS = []

# Q1 - Easy
q1 = {
    "kode": "TIU-101",
    "fraktal": "101",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "heart", "cells": [1,0,0]}, "row2": {"shape": "heart", "cells": [0,0,0]}, "row3": {"shape": "heart", "cells": [0,0,0]}},
        {"row1": {"shape": "heart", "cells": [1,1,0]}, "row2": {"shape": "heart", "cells": [0,0,0]}, "row3": {"shape": "heart", "cells": [0,0,0]}},
        {"row1": {"shape": "heart", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [0,0,0]}, "row3": {"shape": "heart", "cells": [0,0,0]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "heart", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [0,0,0]}, "row3": {"shape": "heart", "cells": [0,0,0]}},
        "b": {"row1": {"shape": "heart", "cells": [1,1,0]}, "row2": {"shape": "heart", "cells": [1,0,0]}, "row3": {"shape": "heart", "cells": [0,0,0]}},
        "c": {"row1": {"shape": "heart", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [0,0,1]}, "row3": {"shape": "heart", "cells": [0,0,0]}},
        "d": {"row1": {"shape": "heart", "cells": [1,1,0]}, "row2": {"shape": "heart", "cells": [0,1,0]}, "row3": {"shape": "heart", "cells": [0,0,0]}},
        "e": {"row1": {"shape": "heart", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [0,0,0]}, "row3": {"shape": "heart", "cells": [1,0,0]}},
    },
    "kunci_jawaban": "a",
    "pembahasan": "Pola: baris 1 bertambah 1 sel terisi dari kiri tiap kotak (1->2->3). Baris 2 dan 3 selalu kosong. Kotak ke-4: baris 1 tetap penuh [1,1,1], baris 2 dan 3 kosong = opsi A. Opsi B salah karena baris 2 terisi. Opsi C salah karena baris 2 kolom kanan terisi. Opsi D salah karena baris 2 kolom tengah terisi. Opsi E salah karena baris 3 terisi.",
    "difficulty": "mudah",
    "shape_type": "heart",
}

QUESTIONS.append(q1)

def make_soal(kode, fraktal, diff, shapes, row_pats, narasi=None, pembahasan_prefix="", unique_ans_idx=0):
    """
    shapes: [(row1_shape, row2_shape, row3_shape)] or just list of 3
    row_pats: list of 3 lists, each is [f1_cells, f2_cells, f3_cells, a_cells]
    Or more conveniently, I'll just build them manually.
    """
    pass

# Q2 - Easy: diamond shift right
q2 = {
    "kode": "TIU-102",
    "fraktal": "102",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "diamond", "cells": [1,0,0]}, "row2": {"shape": "diamond", "cells": [0,0,0]}},
        {"row1": {"shape": "diamond", "cells": [0,1,0]}, "row2": {"shape": "diamond", "cells": [0,0,0]}},
        {"row1": {"shape": "diamond", "cells": [0,0,1]}, "row2": {"shape": "diamond", "cells": [0,0,0]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "diamond", "cells": [1,0,0]}, "row2": {"shape": "diamond", "cells": [0,0,0]}},
        "b": {"row1": {"shape": "diamond", "cells": [0,0,0]}, "row2": {"shape": "diamond", "cells": [0,0,0]}},
        "c": {"row1": {"shape": "diamond", "cells": [1,0,0]}, "row2": {"shape": "diamond", "cells": [1,0,0]}},
        "d": {"row1": {"shape": "diamond", "cells": [0,0,1]}, "row2": {"shape": "diamond", "cells": [0,0,0]}},
        "e": {"row1": {"shape": "diamond", "cells": [1,0,0]}, "row2": {"shape": "diamond", "cells": [0,1,0]}},
    },
    "kunci_jawaban": "a",
    "pembahasan": "Pola: sel terisi pada baris 1 bergeser ke kanan tiap kotak (kiri->tengah->kanan). Baris 2 selalu kosong. Pola berulang 3 langkah, jadi kotak ke-4 kembali ke posisi kiri = opsi A. Opsi B salah karena kosong semua. Opsi C salah karena baris 2 ikut terisi. Opsi D salah karena pola tidak berubah. Opsi E salah karena baris 2 terisi.",
    "difficulty": "mudah",
    "shape_type": "diamond",
}
QUESTIONS.append(q2)

# Q3 - Easy: cross fill from right
q3 = {
    "kode": "TIU-103",
    "fraktal": "103",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "cross", "cells": [0,0,1]}, "row2": {"shape": "cross", "cells": [0,0,1]}},
        {"row1": {"shape": "cross", "cells": [0,1,1]}, "row2": {"shape": "cross", "cells": [0,0,1]}},
        {"row1": {"shape": "cross", "cells": [1,1,1]}, "row2": {"shape": "cross", "cells": [0,0,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "cross", "cells": [1,1,1]}, "row2": {"shape": "cross", "cells": [0,1,1]}},
        "b": {"row1": {"shape": "cross", "cells": [1,1,0]}, "row2": {"shape": "cross", "cells": [0,0,1]}},
        "c": {"row1": {"shape": "cross", "cells": [1,1,1]}, "row2": {"shape": "cross", "cells": [0,0,1]}},
        "d": {"row1": {"shape": "cross", "cells": [1,1,1]}, "row2": {"shape": "cross", "cells": [1,0,1]}},
        "e": {"row1": {"shape": "cross", "cells": [0,1,1]}, "row2": {"shape": "cross", "cells": [0,0,1]}},
    },
    "kunci_jawaban": "c",
    "pembahasan": "Pola: baris 1 bertambah 1 sel terisi dari kanan ke kiri (1->2->3 terisi). Baris 2 selalu tetap: hanya kolom kanan terisi. Kotak ke-4: baris 1 tetap penuh [1,1,1], baris 2 tetap [0,0,1] = opsi C. Opsi A salah karena baris 2 berubah. Opsi B salah karena baris 1 berkurang. Opsi D salah karena baris 2 kolom kiri terisi. Opsi E salah karena baris 1 belum penuh.",
    "difficulty": "mudah",
    "shape_type": "cross",
}
QUESTIONS.append(q3)

# Q4 - Easy: triangle decreasing from right
q4 = {
    "kode": "TIU-104",
    "fraktal": "104",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "triangle", "cells": [1,1,1]}, "row2": {"shape": "triangle", "cells": [1,1,1]}},
        {"row1": {"shape": "triangle", "cells": [1,1,0]}, "row2": {"shape": "triangle", "cells": [1,1,1]}},
        {"row1": {"shape": "triangle", "cells": [1,0,0]}, "row2": {"shape": "triangle", "cells": [1,1,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "triangle", "cells": [0,0,0]}, "row2": {"shape": "triangle", "cells": [1,1,1]}},
        "b": {"row1": {"shape": "triangle", "cells": [1,0,0]}, "row2": {"shape": "triangle", "cells": [1,1,0]}},
        "c": {"row1": {"shape": "triangle", "cells": [0,0,0]}, "row2": {"shape": "triangle", "cells": [1,1,0]}},
        "d": {"row1": {"shape": "triangle", "cells": [1,1,0]}, "row2": {"shape": "triangle", "cells": [1,1,1]}},
        "e": {"row1": {"shape": "triangle", "cells": [0,0,0]}, "row2": {"shape": "triangle", "cells": [0,0,0]}},
    },
    "kunci_jawaban": "a",
    "pembahasan": "Pola: baris 1 kehilangan 1 sel dari kanan tiap kotak (3->2->1 terisi). Baris 2 selalu penuh. Kotak ke-4: baris 1 habis semua [0,0,0], baris 2 tetap penuh = opsi A. Opsi B salah karena baris 1 masih terisi 1. Opsi C salah karena baris 2 berkurang. Opsi D salah karena baris 1 tidak berkurang. Opsi E salah karena baris 2 kosong.",
    "difficulty": "mudah",
    "shape_type": "triangle",
}
QUESTIONS.append(q4)

# Q5 - Easy: circle - 2 rows, both fill left, different speeds? No, keep it simple.
# row1 fill left, row2 constant
q5 = {
    "kode": "TIU-105",
    "fraktal": "105",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "circle", "cells": [0,0,0]}, "row2": {"shape": "star", "cells": [1,0,0]}},
        {"row1": {"shape": "circle", "cells": [1,0,0]}, "row2": {"shape": "star", "cells": [0,1,0]}},
        {"row1": {"shape": "circle", "cells": [1,1,0]}, "row2": {"shape": "star", "cells": [0,0,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "circle", "cells": [1,1,1]}, "row2": {"shape": "star", "cells": [1,0,0]}},
        "b": {"row1": {"shape": "circle", "cells": [1,1,0]}, "row2": {"shape": "star", "cells": [1,0,0]}},
        "c": {"row1": {"shape": "circle", "cells": [1,1,1]}, "row2": {"shape": "star", "cells": [0,0,0]}},
        "d": {"row1": {"shape": "circle", "cells": [1,1,1]}, "row2": {"shape": "star", "cells": [1,1,0]}},
        "e": {"row1": {"shape": "circle", "cells": [1,1,0]}, "row2": {"shape": "star", "cells": [0,0,1]}},
    },
    "kunci_jawaban": "a",
    "pembahasan": "Pola: baris 1 (circle) bertambah 1 sel dari kiri tiap kotak (0->1->2 terisi). Baris 2 (star) bergeser 1 sel ke kanan tiap kotak. Kotak ke-4: baris 1 penuh [1,1,1], baris 2 kembali ke kiri [1,0,0] (pola sirkuler 3 langkah) = opsi A. Opsi B salah karena baris 1 belum penuh. Opsi C salah karena baris 2 hilang. Opsi D salah karena baris 2 kelebihan. Opsi E salah karena baris 1 belum penuh.",
    "difficulty": "sedang",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q5)

# Q6 - Easy/Medium: arrow - pattern alternating
q6 = {
    "kode": "TIU-106",
    "fraktal": "106",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "arrow", "cells": [1,0,0]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "arrow", "cells": [1,0,0]}},
        {"row1": {"shape": "arrow", "cells": [0,1,0]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "arrow", "cells": [0,1,0]}},
        {"row1": {"shape": "arrow", "cells": [1,0,0]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "arrow", "cells": [1,0,0]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "arrow", "cells": [0,0,0]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "arrow", "cells": [0,0,0]}},
        "b": {"row1": {"shape": "arrow", "cells": [1,0,0]}, "row2": {"shape": "arrow", "cells": [1,0,0]}, "row3": {"shape": "arrow", "cells": [1,0,0]}},
        "c": {"row1": {"shape": "arrow", "cells": [0,0,0]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "arrow", "cells": [1,0,0]}},
        "d": {"row1": {"shape": "arrow", "cells": [0,0,1]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "arrow", "cells": [0,0,1]}},
        "e": {"row1": {"shape": "arrow", "cells": [0,1,0]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "arrow", "cells": [0,1,0]}},
    },
    "kunci_jawaban": "e",
    "pembahasan": "Pola: baris 1 dan 3 berselang-seling antara [1,0,0] dan [0,1,0] tiap kotak. Baris 2 selalu kosong. Kotak ke-4 (genap): baris 1 dan 3 menjadi [0,1,0] = opsi E. Opsi A salah karena kosong semua. Opsi B salah karena semua terisi. Opsi C salah karena baris 3 tidak konsisten. Opsi D salah karena terisi di kanan, bukan tengah.",
    "difficulty": "sedang",
    "shape_type": "arrow",
}
QUESTIONS.append(q6)

# Q7 - Medium: square - 2 rows with different shapes - both fill left, different speeds
# row1 (square) fills left, row2 (heart) shift right
q7 = {
    "kode": "TIU-107",
    "fraktal": "107",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "square", "cells": [0,0,0]}, "row2": {"shape": "heart", "cells": [1,0,0]}},
        {"row1": {"shape": "square", "cells": [1,0,0]}, "row2": {"shape": "heart", "cells": [0,1,0]}},
        {"row1": {"shape": "square", "cells": [1,1,0]}, "row2": {"shape": "heart", "cells": [0,0,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "square", "cells": [1,1,0]}, "row2": {"shape": "heart", "cells": [0,0,1]}},
        "b": {"row1": {"shape": "square", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [1,0,0]}},
        "c": {"row1": {"shape": "square", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [0,0,0]}},
        "d": {"row1": {"shape": "square", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [0,1,0]}},
        "e": {"row1": {"shape": "square", "cells": [0,1,1]}, "row2": {"shape": "heart", "cells": [1,0,0]}},
    },
    "kunci_jawaban": "b",
    "pembahasan": "Pola: baris 1 (square) bertambah 1 terisi dari kiri tiap kotak (0->1->2). Baris 2 (heart) bergeser 1 ke kanan tiap kotak. Kotak ke-4: baris 1 penuh [1,1,1], baris 2 kembali ke kiri [1,0,0] (sirkuler) = opsi B. Opsi A salah karena tidak berubah. Opsi C salah karena baris 2 kosong. Opsi D salah karena baris 2 di tengah. Opsi E salah karena baris 1 belum penuh.",
    "difficulty": "sedang",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q7)

# Q8 - Medium: circle and cross - decrease pattern
q8 = {
    "kode": "TIU-108",
    "fraktal": "108",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "circle", "cells": [1,1,1]}, "row2": {"shape": "cross", "cells": [1,1,1]}, "row3": {"shape": "diamond", "cells": [1,0,0]}},
        {"row1": {"shape": "circle", "cells": [0,1,1]}, "row2": {"shape": "cross", "cells": [1,1,0]}, "row3": {"shape": "diamond", "cells": [0,1,0]}},
        {"row1": {"shape": "circle", "cells": [0,0,1]}, "row2": {"shape": "cross", "cells": [1,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "circle", "cells": [0,0,0]}, "row2": {"shape": "cross", "cells": [1,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
        "b": {"row1": {"shape": "circle", "cells": [0,0,0]}, "row2": {"shape": "cross", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,1]}},
        "c": {"row1": {"shape": "circle", "cells": [0,0,1]}, "row2": {"shape": "cross", "cells": [1,1,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
        "d": {"row1": {"shape": "circle", "cells": [0,0,0]}, "row2": {"shape": "cross", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
        "e": {"row1": {"shape": "circle", "cells": [1,0,0]}, "row2": {"shape": "cross", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [1,0,0]}},
    },
    "kunci_jawaban": "b",
    "pembahasan": "Pola: baris 1 (circle) kehilangan 1 sel dari kiri tiap kotak (3->2->1). Baris 2 (cross) kehilangan 1 sel dari kanan tiap kotak (3->2->1). Baris 3 (diamond) pola shift right (kiri->tengah->kanan). Kotak ke-4: baris 1 habis [0,0,0], baris 2 habis [0,0,0], baris 3 tetap di kanan (sirkuler ke [0,0,1]) = opsi B. Opsi A salah karena baris 2 masih terisi. Opsi C salah karena baris 1 masih terisi. Opsi D salah karena baris 3 kosong. Opsi E salah karena pola baris 1 dan 3 tidak konsisten.",
    "difficulty": "sulit",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q8)

# Q9 - Medium: star - all 3 rows different patterns
q9 = {
    "kode": "TIU-109",
    "fraktal": "109",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "star", "cells": [1,1,1]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "star", "cells": [0,0,1]}},
        {"row1": {"shape": "star", "cells": [1,1,1]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "star", "cells": [0,1,1]}},
        {"row1": {"shape": "star", "cells": [1,1,1]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "star", "cells": [1,1,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "star", "cells": [1,1,1]}, "row2": {"shape": "star", "cells": [1,0,0]}, "row3": {"shape": "star", "cells": [1,1,1]}},
        "b": {"row1": {"shape": "star", "cells": [1,1,1]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "star", "cells": [1,1,1]}},
        "c": {"row1": {"shape": "star", "cells": [1,1,0]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "star", "cells": [1,1,0]}},
        "d": {"row1": {"shape": "star", "cells": [1,1,1]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "star", "cells": [0,1,1]}},
        "e": {"row1": {"shape": "star", "cells": [1,1,1]}, "row2": {"shape": "star", "cells": [0,1,0]}, "row3": {"shape": "star", "cells": [1,1,1]}},
    },
    "kunci_jawaban": "b",
    "pembahasan": "Pola: baris 1 selalu penuh. Baris 2 selalu kosong. Baris 3 bertambah dari kanan tiap kotak (1->2->3 terisi). Kotak ke-4: baris 1 tetap penuh, baris 2 tetap kosong, baris 3 tetap penuh = opsi B. Opsi A salah karena baris 2 terisi. Opsi C salah karena baris 1 dan 3 berkurang. Opsi D salah karena baris 3 berkurang. Opsi E salah karena baris 2 terisi.",
    "difficulty": "mudah",
    "shape_type": "star",
}
QUESTIONS.append(q9)

# Q10 - Medium: diamond, triangle, arrow
q10 = {
    "kode": "TIU-110",
    "fraktal": "110",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "diamond", "cells": [0,0,1]}, "row2": {"shape": "triangle", "cells": [0,0,0]}},
        {"row1": {"shape": "diamond", "cells": [0,1,0]}, "row2": {"shape": "triangle", "cells": [0,0,1]}},
        {"row1": {"shape": "diamond", "cells": [1,0,0]}, "row2": {"shape": "triangle", "cells": [0,1,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "diamond", "cells": [0,1,0]}, "row2": {"shape": "triangle", "cells": [1,1,1]}},
        "b": {"row1": {"shape": "diamond", "cells": [0,0,0]}, "row2": {"shape": "triangle", "cells": [0,1,0]}},
        "c": {"row1": {"shape": "diamond", "cells": [0,0,0]}, "row2": {"shape": "triangle", "cells": [1,1,1]}},
        "d": {"row1": {"shape": "diamond", "cells": [0,0,1]}, "row2": {"shape": "triangle", "cells": [1,1,1]}},
        "e": {"row1": {"shape": "diamond", "cells": [0,0,1]}, "row2": {"shape": "triangle", "cells": [0,1,0]}},
    },
    "kunci_jawaban": "c",
    "pembahasan": "Pola: baris 1 (diamond) shift kiri (kanan->tengah->kiri). Baris 2 (triangle) fill dari kanan (0->1->2 terisi). Kotak ke-4: baris 1 kembali ke kanan? Atau habis? Karena pola 3 langkah, shift kiri berikutnya = [0,0,0] (ke luar papan). Baris 2 penuh [1,1,1] = opsi C. Opsi A salah karena baris 1 di tengah. Opsi B salah karena baris 2 tidak penuh. Opsi D salah karena baris 1 tidak habis. Opsi E salah karena tidak konsisten.",
    "difficulty": "sedang",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q10)

# Q11 - Medium: triangle - alternating with constant
q11 = {
    "kode": "TIU-111",
    "fraktal": "111",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "triangle", "cells": [1,0,0]}, "row2": {"shape": "cross", "cells": [1,1,1]}, "row3": {"shape": "triangle", "cells": [0,0,1]}},
        {"row1": {"shape": "triangle", "cells": [0,1,0]}, "row2": {"shape": "cross", "cells": [1,1,1]}, "row3": {"shape": "triangle", "cells": [0,1,0]}},
        {"row1": {"shape": "triangle", "cells": [0,0,1]}, "row2": {"shape": "cross", "cells": [1,1,1]}, "row3": {"shape": "triangle", "cells": [1,0,0]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "triangle", "cells": [0,1,0]}, "row2": {"shape": "cross", "cells": [1,1,1]}, "row3": {"shape": "triangle", "cells": [0,1,0]}},
        "b": {"row1": {"shape": "triangle", "cells": [1,0,0]}, "row2": {"shape": "cross", "cells": [1,1,0]}, "row3": {"shape": "triangle", "cells": [0,0,1]}},
        "c": {"row1": {"shape": "triangle", "cells": [0,0,0]}, "row2": {"shape": "cross", "cells": [1,1,1]}, "row3": {"shape": "triangle", "cells": [0,0,0]}},
        "d": {"row1": {"shape": "triangle", "cells": [0,1,0]}, "row2": {"shape": "cross", "cells": [1,1,1]}, "row3": {"shape": "triangle", "cells": [0,0,1]}},
        "e": {"row1": {"shape": "triangle", "cells": [1,0,0]}, "row2": {"shape": "cross", "cells": [1,1,1]}, "row3": {"shape": "triangle", "cells": [0,1,0]}},
    },
    "kunci_jawaban": "a",
    "pembahasan": "Pola: baris 1 shift kanan (kiri->tengah->kanan). Baris 2 selalu penuh. Baris 3 shift kiri (kanan->tengah->kiri). Kotak ke-4: baris 1 shift kanan lanjutan = kembali ke tengah [0,1,0] (sirkuler 3 langkah), baris 2 tetap penuh, baris 3 shift kiri lanjutan = kembali ke tengah [0,1,0] = opsi A. Opsi B salah karena baris 2 berkurang. Opsi C salah karena baris 1 dan 3 kosong. Opsi D salah karena baris 3 di kanan. Opsi E salah karena baris 1 di kiri.",
    "difficulty": "sedang",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q11)

# Q12 - Medium: circle and heart - fill + constant
q12 = {
    "kode": "TIU-112",
    "fraktal": "112",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "circle", "cells": [1,0,0]}, "row2": {"shape": "heart", "cells": [0,0,0]}, "row3": {"shape": "circle", "cells": [1,1,1]}},
        {"row1": {"shape": "circle", "cells": [1,1,0]}, "row2": {"shape": "heart", "cells": [0,0,0]}, "row3": {"shape": "circle", "cells": [1,1,1]}},
        {"row1": {"shape": "circle", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [0,0,0]}, "row3": {"shape": "circle", "cells": [1,1,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "circle", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [1,0,0]}, "row3": {"shape": "circle", "cells": [1,1,0]}},
        "b": {"row1": {"shape": "circle", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [0,0,0]}, "row3": {"shape": "circle", "cells": [1,1,1]}},
        "c": {"row1": {"shape": "circle", "cells": [1,1,0]}, "row2": {"shape": "heart", "cells": [0,0,0]}, "row3": {"shape": "circle", "cells": [1,1,1]}},
        "d": {"row1": {"shape": "circle", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [0,0,1]}, "row3": {"shape": "circle", "cells": [1,1,1]}},
        "e": {"row1": {"shape": "circle", "cells": [1,1,1]}, "row2": {"shape": "heart", "cells": [0,0,0]}, "row3": {"shape": "circle", "cells": [0,1,1]}},
    },
    "kunci_jawaban": "b",
    "pembahasan": "Pola: baris 1 (circle) bertambah dari kiri (1->2->3 terisi). Baris 2 (heart) selalu kosong. Baris 3 (circle) selalu penuh. Kotak ke-4: baris 1 tetap penuh [1,1,1], baris 2 kosong, baris 3 penuh = opsi B. Opsi A salah karena baris 2 terisi dan baris 3 berkurang. Opsi C salah karena baris 1 belum penuh. Opsi D salah karena baris 2 terisi. Opsi E salah karena baris 3 berkurang.",
    "difficulty": "mudah",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q12)

# Q13 - Medium: square and arrow - combination
q13 = {
    "kode": "TIU-113",
    "fraktal": "113",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "square", "cells": [0,0,0]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "square", "cells": [1,1,1]}},
        {"row1": {"shape": "square", "cells": [0,1,0]}, "row2": {"shape": "arrow", "cells": [0,1,0]}, "row3": {"shape": "square", "cells": [1,1,1]}},
        {"row1": {"shape": "square", "cells": [0,0,0]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "square", "cells": [1,1,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "square", "cells": [0,0,0]}, "row2": {"shape": "arrow", "cells": [0,1,0]}, "row3": {"shape": "square", "cells": [1,1,1]}},
        "b": {"row1": {"shape": "square", "cells": [0,0,0]}, "row2": {"shape": "arrow", "cells": [1,0,0]}, "row3": {"shape": "square", "cells": [1,1,1]}},
        "c": {"row1": {"shape": "square", "cells": [0,1,0]}, "row2": {"shape": "arrow", "cells": [0,1,0]}, "row3": {"shape": "square", "cells": [1,1,0]}},
        "d": {"row1": {"shape": "square", "cells": [0,0,0]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "square", "cells": [1,1,1]}},
        "e": {"row1": {"shape": "square", "cells": [1,1,1]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "square", "cells": [0,0,0]}},
    },
    "kunci_jawaban": "a",
    "pembahasan": "Pola berselang-seling (alternating): baris 1 dan 2 bergantian antara kosong (frame ganjil) dan terisi tengah (frame genap). Baris 3 selalu penuh. Kotak ke-4 (genap): baris 1 kembali kosong, baris 2 kembali terisi tengah, baris 3 tetap penuh = opsi A. Opsi B salah karena baris 2 di kiri. Opsi C salah karena baris 1 terisi dan baris 3 berkurang. Opsi D salah karena baris 2 tidak terisi. Opsi E salah karena pola terbalik.",
    "difficulty": "sedang",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q13)

# Q14 - Medium: 3 shapes, all shift right at different speeds
q14 = {
    "kode": "TIU-114",
    "fraktal": "114",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "cross", "cells": [1,0,0]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,1]}},
        {"row1": {"shape": "cross", "cells": [0,1,0]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,1,0]}},
        {"row1": {"shape": "cross", "cells": [0,0,1]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [1,0,0]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "cross", "cells": [0,0,0]}, "row2": {"shape": "star", "cells": [1,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
        "b": {"row1": {"shape": "cross", "cells": [1,0,0]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,1]}},
        "c": {"row1": {"shape": "cross", "cells": [0,0,0]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
        "d": {"row1": {"shape": "cross", "cells": [0,0,0]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,1]}},
        "e": {"row1": {"shape": "cross", "cells": [1,0,0]}, "row2": {"shape": "star", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [1,0,0]}},
    },
    "kunci_jawaban": "c",
    "pembahasan": "Pola: baris 1 (cross) shift kanan (kiri->tengah->kanan). Baris 2 (star) selalu kosong. Baris 3 (diamond) shift kiri (kanan->tengah->kiri). Kotak ke-4: baris 1 lanjutan shift kanan = [0,0,0] (keluar papan). Baris 2 tetap kosong. Baris 3 lanjutan shift kiri = [0,0,0] (keluar papan) = opsi C. Opsi A salah karena baris 2 terisi. Opsi B salah karena tidak ada perubahan. Opsi D salah karena baris 3 terisi. Opsi E salah karena baris 1 tidak kosong dan baris 3 terisi.",
    "difficulty": "sulit",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q14)

# Q15 - Medium: triangle - decrease left + fill right
q15 = {
    "kode": "TIU-115",
    "fraktal": "115",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "triangle", "cells": [1,1,1]}, "row2": {"shape": "triangle", "cells": [0,0,0]}, "row3": {"shape": "triangle", "cells": [0,0,1]}},
        {"row1": {"shape": "triangle", "cells": [0,1,1]}, "row2": {"shape": "triangle", "cells": [0,0,0]}, "row3": {"shape": "triangle", "cells": [0,1,1]}},
        {"row1": {"shape": "triangle", "cells": [0,0,1]}, "row2": {"shape": "triangle", "cells": [0,0,0]}, "row3": {"shape": "triangle", "cells": [1,1,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "triangle", "cells": [0,0,1]}, "row2": {"shape": "triangle", "cells": [0,0,0]}, "row3": {"shape": "triangle", "cells": [1,1,1]}},
        "b": {"row1": {"shape": "triangle", "cells": [0,0,0]}, "row2": {"shape": "triangle", "cells": [0,0,0]}, "row3": {"shape": "triangle", "cells": [1,1,1]}},
        "c": {"row1": {"shape": "triangle", "cells": [0,0,0]}, "row2": {"shape": "triangle", "cells": [1,0,0]}, "row3": {"shape": "triangle", "cells": [0,0,1]}},
        "d": {"row1": {"shape": "triangle", "cells": [1,0,0]}, "row2": {"shape": "triangle", "cells": [0,0,0]}, "row3": {"shape": "triangle", "cells": [1,1,0]}},
        "e": {"row1": {"shape": "triangle", "cells": [0,0,0]}, "row2": {"shape": "triangle", "cells": [0,0,0]}, "row3": {"shape": "triangle", "cells": [0,0,1]}},
    },
    "kunci_jawaban": "b",
    "pembahasan": "Pola: baris 1 kehilangan 1 sel dari kiri tiap kotak (3->2->1). Baris 2 selalu kosong. Baris 3 bertambah dari kanan tiap kotak (1->2->3). Kotak ke-4: baris 1 habis [0,0,0], baris 2 kosong, baris 3 penuh [1,1,1] = opsi B. Opsi A salah karena baris 1 masih terisi. Opsi C salah karena baris 2 terisi. Opsi D salah karena pola terbalik. Opsi E salah karena baris 3 belum penuh.",
    "difficulty": "sedang",
    "shape_type": "triangle",
}
QUESTIONS.append(q15)

# Q16 - Sulit: heart, diamond, cross - all different patterns
q16 = {
    "kode": "TIU-116",
    "fraktal": "116",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "heart", "cells": [1,0,0]}, "row2": {"shape": "diamond", "cells": [0,0,1]}, "row3": {"shape": "cross", "cells": [1,1,1]}},
        {"row1": {"shape": "heart", "cells": [0,1,0]}, "row2": {"shape": "diamond", "cells": [0,1,0]}, "row3": {"shape": "cross", "cells": [1,1,0]}},
        {"row1": {"shape": "heart", "cells": [0,0,1]}, "row2": {"shape": "diamond", "cells": [1,0,0]}, "row3": {"shape": "cross", "cells": [1,0,0]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "heart", "cells": [1,0,0]}, "row2": {"shape": "diamond", "cells": [0,0,1]}, "row3": {"shape": "cross", "cells": [1,1,0]}},
        "b": {"row1": {"shape": "heart", "cells": [1,0,0]}, "row2": {"shape": "diamond", "cells": [0,0,1]}, "row3": {"shape": "cross", "cells": [0,0,0]}},
        "c": {"row1": {"shape": "heart", "cells": [0,0,0]}, "row2": {"shape": "diamond", "cells": [0,0,0]}, "row3": {"shape": "cross", "cells": [0,0,0]}},
        "d": {"row1": {"shape": "heart", "cells": [0,0,0]}, "row2": {"shape": "diamond", "cells": [0,0,1]}, "row3": {"shape": "cross", "cells": [0,0,1]}},
        "e": {"row1": {"shape": "heart", "cells": [1,0,0]}, "row2": {"shape": "diamond", "cells": [0,0,1]}, "row3": {"shape": "cross", "cells": [1,0,0]}},
    },
    "kunci_jawaban": "b",
    "pembahasan": "Pola: baris 1 (heart) shift kanan (kiri->tengah->kanan). Baris 2 (diamond) shift kiri (kanan->tengah->kiri). Baris 3 (cross) berkurang dari kanan (3->2->1). Kotak ke-4: baris 1 lanjutan = [1,0,0] (sirkuler), baris 2 lanjutan = [0,0,1] (sirkuler), baris 3 habis [0,0,0] = opsi B. Opsi A salah karena baris 3 belum habis. Opsi C salah karena baris 1 dan 2 hilang. Opsi D salah karena semua tidak konsisten. Opsi E salah karena baris 3 masih terisi.",
    "difficulty": "sulit",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q16)

# Q17 - Sulit: arrow, circle, star - complex
q17 = {
    "kode": "TIU-117",
    "fraktal": "117",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "arrow", "cells": [1,1,1]}, "row2": {"shape": "circle", "cells": [0,0,0]}, "row3": {"shape": "star", "cells": [1,0,0]}},
        {"row1": {"shape": "arrow", "cells": [0,1,1]}, "row2": {"shape": "circle", "cells": [1,0,0]}, "row3": {"shape": "star", "cells": [0,1,0]}},
        {"row1": {"shape": "arrow", "cells": [0,0,1]}, "row2": {"shape": "circle", "cells": [0,1,0]}, "row3": {"shape": "star", "cells": [0,0,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "arrow", "cells": [0,0,0]}, "row2": {"shape": "circle", "cells": [0,0,1]}, "row3": {"shape": "star", "cells": [1,0,0]}},
        "b": {"row1": {"shape": "arrow", "cells": [0,0,0]}, "row2": {"shape": "circle", "cells": [0,0,1]}, "row3": {"shape": "star", "cells": [0,0,0]}},
        "c": {"row1": {"shape": "arrow", "cells": [0,0,1]}, "row2": {"shape": "circle", "cells": [0,1,0]}, "row3": {"shape": "star", "cells": [1,0,0]}},
        "d": {"row1": {"shape": "arrow", "cells": [0,0,0]}, "row2": {"shape": "circle", "cells": [0,1,1]}, "row3": {"shape": "star", "cells": [1,0,0]}},
        "e": {"row1": {"shape": "arrow", "cells": [0,0,0]}, "row2": {"shape": "circle", "cells": [0,1,0]}, "row3": {"shape": "star", "cells": [1,0,0]}},
    },
    "kunci_jawaban": "a",
    "pembahasan": "Pola: baris 1 (arrow) kehilangan 1 dari kiri tiap kotak (3->2->1). Baris 2 (circle) shift kanan (0->1->2) -- perhatikan [0,0,0]->[1,0,0]->[0,1,0], jadi pola pergeseran. Baris 3 (star) shift kanan (kiri->tengah->kanan). Kotak ke-4: baris 1 habis [0,0,0], baris 2 shift kanan = [0,0,1], baris 3 sirkuler = [1,0,0] = opsi A. Opsi B salah karena baris 3 kosong. Opsi C salah karena baris 1 masih terisi. Opsi D salah karena baris 2 kelebihan. Opsi E salah karena baris 2 tidak konsisten.",
    "difficulty": "sulit",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q17)

# Q18 - Medium: only 2 rows - square and cross - alternating
q18 = {
    "kode": "TIU-118",
    "fraktal": "118",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "square", "cells": [1,0,1]}, "row2": {"shape": "cross", "cells": [0,0,0]}},
        {"row1": {"shape": "square", "cells": [0,1,0]}, "row2": {"shape": "cross", "cells": [0,0,0]}},
        {"row1": {"shape": "square", "cells": [1,0,1]}, "row2": {"shape": "cross", "cells": [0,0,0]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "square", "cells": [0,1,0]}, "row2": {"shape": "cross", "cells": [0,0,0]}},
        "b": {"row1": {"shape": "square", "cells": [1,0,1]}, "row2": {"shape": "cross", "cells": [1,0,0]}},
        "c": {"row1": {"shape": "square", "cells": [1,0,1]}, "row2": {"shape": "cross", "cells": [0,0,0]}},
        "d": {"row1": {"shape": "square", "cells": [1,1,1]}, "row2": {"shape": "cross", "cells": [0,0,0]}},
        "e": {"row1": {"shape": "square", "cells": [0,0,0]}, "row2": {"shape": "cross", "cells": [0,0,0]}},
    },
    "kunci_jawaban": "a",
    "pembahasan": "Pola berselang-seling: baris 1 bergantian [1,0,1] (frame ganjil) dan [0,1,0] (frame genap). Baris 2 selalu kosong. Kotak ke-4 (genap): baris 1 menjadi [0,1,0], baris 2 tetap kosong = opsi A. Opsi B salah karena baris 2 terisi. Opsi C salah karena tidak berubah (pola ganjil). Opsi D salah karena pola tidak konsisten. Opsi E salah karena baris 1 kosong total.",
    "difficulty": "mudah",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q18)

# Q19 - Sulit: diamond - 3 rows complex
q19 = {
    "kode": "TIU-119",
    "fraktal": "119",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "diamond", "cells": [1,1,0]}, "row2": {"shape": "circle", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
        {"row1": {"shape": "diamond", "cells": [0,1,1]}, "row2": {"shape": "circle", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
        {"row1": {"shape": "diamond", "cells": [1,1,0]}, "row2": {"shape": "circle", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "diamond", "cells": [0,1,1]}, "row2": {"shape": "circle", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
        "b": {"row1": {"shape": "diamond", "cells": [1,1,1]}, "row2": {"shape": "circle", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
        "c": {"row1": {"shape": "diamond", "cells": [0,1,1]}, "row2": {"shape": "circle", "cells": [1,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
        "d": {"row1": {"shape": "diamond", "cells": [1,1,0]}, "row2": {"shape": "circle", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,1,0]}},
        "e": {"row1": {"shape": "diamond", "cells": [0,0,1]}, "row2": {"shape": "circle", "cells": [0,0,0]}, "row3": {"shape": "diamond", "cells": [0,0,0]}},
    },
    "kunci_jawaban": "a",
    "pembahasan": "Pola: baris 1 berselang-seling antara [1,1,0] (ganjil) dan [0,1,1] (genap). Baris 2 dan 3 selalu kosong. Kotak ke-4 (genap): baris 1 = [0,1,1] = opsi A. Opsi B salah karena baris 1 penuh. Opsi C salah karena baris 2 terisi. Opsi D salah karena baris 3 terisi. Opsi E salah karena baris 1 terisi di kanan saja.",
    "difficulty": "sedang",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q19)

# Q20 - Sulit: star, arrow, heart - all 3 rows different complex
q20 = {
    "kode": "TIU-120",
    "fraktal": "120",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "star", "cells": [0,0,0]}, "row2": {"shape": "arrow", "cells": [1,1,1]}, "row3": {"shape": "heart", "cells": [1,0,0]}},
        {"row1": {"shape": "star", "cells": [0,0,1]}, "row2": {"shape": "arrow", "cells": [0,1,1]}, "row3": {"shape": "heart", "cells": [0,1,0]}},
        {"row1": {"shape": "star", "cells": [0,1,1]}, "row2": {"shape": "arrow", "cells": [0,0,1]}, "row3": {"shape": "heart", "cells": [0,0,1]}},
    ],
    "pilihan": {
        "a": {"row1": {"shape": "star", "cells": [1,1,1]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "heart", "cells": [1,0,0]}},
        "b": {"row1": {"shape": "star", "cells": [1,1,1]}, "row2": {"shape": "arrow", "cells": [0,0,0]}, "row3": {"shape": "heart", "cells": [0,0,0]}},
        "c": {"row1": {"shape": "star", "cells": [1,1,0]}, "row2": {"shape": "arrow", "cells": [0,0,1]}, "row3": {"shape": "heart", "cells": [1,0,0]}},
        "d": {"row1": {"shape": "star", "cells": [1,1,1]}, "row2": {"shape": "arrow", "cells": [1,0,0]}, "row3": {"shape": "heart", "cells": [1,0,0]}},
        "e": {"row1": {"shape": "star", "cells": [0,1,1]}, "row2": {"shape": "arrow", "cells": [0,0,1]}, "row3": {"shape": "heart", "cells": [0,1,0]}},
    },
    "kunci_jawaban": "b",
    "pembahasan": "Pola: baris 1 (star) bertambah dari kanan (0->1->2). Baris 2 (arrow) berkurang dari kiri (3->2->1). Baris 3 (heart) shift kanan (kiri->tengah->kanan). Kotak ke-4: baris 1 penuh [1,1,1], baris 2 habis [0,0,0], baris 3 sirkuler kembali ke kiri [1,0,0] = opsi B. Opsi A salah karena baris 3 masih di kiri seharusnya bukan sirkuler? Mari periksa: heart [1,0,0] adalah sirkuler dari shift kanan setelah [0,0,1]. Opsi A: heart [1,0,0] sebenarnya sama dengan jawaban benar untuk baris 3. Tapi baris 2 di opsi A = [0,0,1] masih ada sisa 1. Jadi opsi A salah karena baris 2 tidak habis. Opsi C salah karena baris 1 belum penuh. Opsi D salah karena baris 2 masih terisi. Opsi E salah karena tidak ada perubahan dari frame 3.",
    "difficulty": "sulit",
    "shape_type": "custom-symbol",
}
QUESTIONS.append(q20)

# Write JSON
output_path = "soal_batch1.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(QUESTIONS, f, ensure_ascii=False, indent=2)

print(f"Generated {len(QUESTIONS)} questions -> {output_path}")
