from typing import TypedDict, Union

class TokenData(TypedDict):
    token: str

class LoginResponseSuccess(TypedDict):
    status: str
    data: TokenData

class LoginResponseError(TypedDict):
    status: str
    message: str

LoginResponse = Union[LoginResponseSuccess, LoginResponseError]


class Soal(TypedDict):
    praktikum_id: str
    judul_soal: str
    input: dict
    expected_output: dict
    deskripsi_soal: str

class ExpectedOutputAndInput(TypedDict):
    expected_output: dict
    input: dict


c


class Mahasiswa:
    token: str
    soal: Soal
    def __init__(self, nama: str, nim: str, password: str) -> None:
        self.nama = nama
        self.nim = nim
        self.password = password


    def login(self)-> LoginResponse:
        return LoginResponseSuccess(status='ok', data={'token': self.token})

    def get_soal(self, soal_id)-> None:
        self.soal = Soal()


    @staticmethod
    def get_deskripsi_soal(self) -> str:
        return self.soal.deskripsi_soal

    @staticmethod
    def get_input_and_expected_outputs(self) -> ExpectedOutputAndInput:
        expected = ExpectedOutputAndInput(expected_output=self.soal.expected_output, input=self.soal.input)
        return expected

    @staticmethod
    def validate_answer(self, answer: bool) -> str:
        return "ok"

    @staticmethod
    def get_nilai_by_soal(self) -> str:
        return "ok"

    @staticmethod
    def get_nilai_by_praktikum(self, praktikum_id: str) -> str:
        return "ok"

