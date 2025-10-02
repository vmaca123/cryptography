def encrypt_rail_fence(plaintext: str, rails: int, normalize: bool = False) -> str:
    """
    Rail-Fence 암호화
    - plaintext: 입력 문자열
    - rails: 레일 수 (키)
    - normalize: True 이면 알파벳만 대문자로 유지 (공백/구두점 제거),
    False 이면 원문 그대로(공백/특수문자 포함) 처리
    """
    if rails <= 1:
        return plaintext  # 의미 없음

    if normalize:
        # 알파벳만 대문자로 보관 (필요 시 한글/다른 문자 처리는 따로 구현)
        import re
        plaintext = re.sub(r'[^A-Za-z]', '', plaintext).upper()

    # 레일 초기화
    fence = ['' for _ in range(rails)]
    rail = 0
    direction = 1  # 1: 아래로, -1: 위로

    for ch in plaintext:
        fence[rail] += ch
        rail += direction
        if rail == rails:      # 바닥에 닿으면 방향 전환
            rail = rails - 2
            direction = -1
        elif rail == -1:       # 꼭대기에 닿으면 방향 전환
            rail = 1
            direction = 1

    # 각 레일을 순서대로 합친 것이 암호문
    return ''.join(fence)


def decrypt_rail_fence(ciphertext: str, rails: int, normalize: bool = False) -> str:
    """
    Rail-Fence 복호화
    - ciphertext: 암호문
    - rails: 레일 수 (키)
    - normalize: 암호화할 때 normalize=True였다면 동일하게 True로 지정하면 된다.
    """
    if rails <= 1:
        return ciphertext

    if normalize:
        import re
        ciphertext = re.sub(r'[^A-Za-z]', '', ciphertext).upper()

    n = len(ciphertext)
    # 먼저 자리표시: 지그재그로 위치를 표시해둠
    pattern = [None] * n
    rail = 0
    direction = 1
    for i in range(n):
        pattern[i] = rail
        rail += direction
        if rail == rails:
            rail = rails - 2
            direction = -1
        elif rail == -1:
            rail = 1
            direction = 1

    # 각 레일별로 몇 글자 들어가는지 계산
    rail_lengths = [0] * rails
    for r in pattern:
        rail_lengths[r] += 1

    # ciphertext를 레일별로 분할해서 할당
    rails_content = []
    idx = 0
    for length in rail_lengths:
        rails_content.append(list(ciphertext[idx:idx+length]))
        idx += length

    # 이제 원래 지그재그 순서대로 다시 뽑아 평문 생성
    result_chars = []
    current_index_in_rail = [0] * rails
    for r in pattern:
        result_chars.append(rails_content[r][current_index_in_rail[r]])
        current_index_in_rail[r] += 1

    return ''.join(result_chars)


# --- 예시 사용 ---
if __name__ == "__main__":
    pt = "HELLO WORLD"
    key = 3
    ct = encrypt_rail_fence(pt, key, normalize=False)
    print("Plaintext:", pt)
    print("Key:", key)
    print("Ciphertext:", ct)
    print("Decrypted:", decrypt_rail_fence(ct, key, normalize=False))

    # normalize 모드 예
    pt2 = "We are discovered. Flee at once!"
    key2 = 3
    ct2 = encrypt_rail_fence(pt2, key2, normalize=True)
    print("\nNormalized Plaintext:", pt2)
    print("Ciphertext (normalized):", ct2)
    print("Decrypted (normalized):", decrypt_rail_fence(ct2, key2, normalize=True))