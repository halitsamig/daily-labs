def solve(text: str) -> str:
    import re

    header = 'Token | Pixels | Rem'
    values = set()
    for item in re.split(r'[,\s]+', text.strip()):
        if not item:
            continue
        match = re.fullmatch(r'([0-9]{1,9})(?:\.([0-9]{1,4}))?(?:px)?', item)
        if not match:
            return 'Invalid spacing value: ' + item
        whole, fraction = match.groups()
        values.add(int(whole) * 10000 + int((fraction or '').ljust(4, '0')))

    def format_number(value: int, places: int) -> str:
        digits = str(value).zfill(places + 1)
        return (digits[:-places] + '.' + digits[-places:]).rstrip('0').rstrip('.')

    rows = [header]
    for index, value in enumerate(sorted(values)):
        pixels = format_number(value, 4)
        rem = format_number(value * 625, 8)
        rows.append(f'--space-{index} | {pixels}px | {rem}rem')
    return '\n'.join(rows)