import re

import streamlit as st


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a // b


def calculate(expression):
    match = re.fullmatch(r'\s*([+-]?\d+)\s*([+*/-])\s*([+-]?\d+)\s*', expression)
    if not match:
        raise ValueError('정수 두 개와 연산자 하나를 입력하세요. 예: 7/2')
    a, operator, b = match.groups()
    operations = {'+': add, '-': subtract, '*': multiply, '/': divide}
    return operations[operator](int(a), int(b))


def button_click(value):
    st.session_state.error = ''
    if value == 'C':
        st.session_state.display = ''
    elif value == '=':
        try:
            st.session_state.display = str(calculate(st.session_state.display))
        except ZeroDivisionError:
            st.session_state.error = '0으로 나눌 수 없습니다.'
        except ValueError as error:
            st.session_state.error = str(error)
    else:
        st.session_state.display += value


def main():
    st.set_page_config(page_title='나의 계산기', page_icon='🧮')
    st.title('나의 계산기')
    if 'display' not in st.session_state:
        st.session_state.display = ''
        st.session_state.error = ''

    st.text_input('계산식 또는 결과', key='display', placeholder='예: 7/2', max_chars=100)
    buttons = [
        ['7', '8', '9', '/'],
        ['4', '5', '6', '*'],
        ['1', '2', '3', '-'],
        ['C', '0', '=', '+'],
    ]
    for row in buttons:
        for column, item in zip(st.columns(4), row):
            column.button(item, on_click=button_click, args=(item,), width='stretch',
                          type='primary' if item == '=' else 'secondary')
    if st.session_state.error:
        st.error(st.session_state.error)
    st.caption('정수 사칙연산 · 나눗셈은 원본과 같은 // 연산입니다. 예: 7/2 → 3')


if __name__ == '__main__':
    main()
