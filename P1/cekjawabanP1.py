import io
import sys

from utils import Mahasiswa
from typing import Callable


soal_ids: dict = {
    "soal1": ""
}

class CekJawabanPretestP1:
    def __init__(self, mhs: Mahasiswa):
        self.mhs = mhs

    def soal_1(self, func: Callable[[], str])->bool:
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        output = func()
        sys.stdout = old_stdout
        if output != self.mhs.nama:
            return False
        return True


    def soal_2(self, func: Callable[[], list[str]])->bool:
        expected_answer = ["float", "int", "str", "bool"]
        answer = func()
        for expected, actual in zip(expected_answer, answer):
            if expected != actual:
                return False
        return True


    def soal_3(self, func: Callable[[int,int], int]) -> bool:
        expected_answers = [12, 10, 17, 18]
        inputs = [
            {
                "x": 6,
                "y": 6,
            },
            {
                "x": 7,
                "y": 3,
            },
            {
                "x": 8,
                "y": 9,
            },
            {
                "x": 10,
                "y": 8,
            }
        ]
        for test_input, expected in zip(inputs, expected_answers):
            actual = func(test_input["x"], test_input["y"])
            if expected != actual:
                return False
        return True

    def soal_4(self, func: Callable[[int], bool]) -> bool:
        expected_answer = [False, True, True, False]
        inputs = [-1, 2, 2, -3]
        for testInput, expected in zip(inputs, expected_answer):
            test = func(testInput)
            if expected != test:
                return False
        return True

    def soal_5(self, func: Callable[[int,int,int,int], str]) -> bool:
        inputs= [[80, 60, 70, 10], [80, 60, 70, 90], [30, 40, 60, 20], [50, 90, 100, 80]]
        expected_answer = ["TIDAK LULUS", "LULUS", "TIDAK LULUS"]
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        for test_input, expected in zip(inputs, expected_answer):
            actual = func(test_input[0], test_input[1], test_input[2], test_input[3])
            if expected != actual:
                return False
        sys.stdout = old_stdout
        return True