from Bio import SeqIO
from collections import Counter, defaultdict
from typing import Dict, List, Tuple, Iterable

START_CODON = 'ATG'
STOP_CODONS = {'TAA', 'TAG', 'TGA'}

# FASTA

def load_records(path: str):
    return list(SeqIO.parse(path, 'fasta'))

def count_records(records):
    return len(records)

def sequence_lengths(records):
    return {r.id: len(r.seq) for r in records}

def longest_shortest_ids(lenghts: Dict[str, int]):
    max_len = max(lenghts.values())
    min_len = min(lenghts.values())
    longest = [sid for sid, l in lenghts.items() if l == max_len]
    shortest = [sid for sid, l in lenghts.items() if l == min_len]

    return (max_len, longest), (min_len, shortest)

# ORFs (forward frames 1-3)
def find_orfs_forward(seq_str: str, frame: int=1):
    if frame not in (1,2,3):
        raise ValueError('frame must be 1, 2, or 3')
    s = seq_str.upper()
    n = len(s)
    out = []
    i = frame -1
    while i <= n -3:
        if s[i:i+3] == START_CODON:
            j = i + 3
            while j <= n - 3:
                if s[j:j+3] in STOP_CODONS:
                    out.append((i+1, j+3, s[i:j+3]))
                    break
                j += 3
        i += 3
    return out

def global_longest_orfs(records, frame: int):
    longest_len = 0
    temp = defaultdict(list)
    for r in records:
        orfs = find_orfs_forward(str(r.seq), frame)
        if not orfs:
            continue
        seq_max = max(len(s) for _, _, s in orfs)
        starts = [st for (st, en, s) in orfs if len(s) == seq_max]
        if seq_max > longest_len:
            longest_len = seq_max
            temp.clear()
            temp[r.id] = starts
        elif seq_max == longest_len and seq_max > 0:
            temp[r.id].extend(starts)
    holders = [(sid, sorted(starts)) for sid, starts in sorted (temp.items())]
    return longest_len, holders

def longest_orfs_for_id(records, frame:int, target_id: str):
    rec = next((r for r in records if r.id == target_id), None)
    if rec is None:
        return None, []
    orfs = find_orfs_forward(str(rec.seq), frame)
    if not orfs:
        return 0, []
    max_len = max(len(s) for _, _, s in orfs)
    winners = [(st, en, s) for (st, en, s) in orfs if len(s) == max_len]
    return max_len, winners

# Repeats
def iter_kmers(s: str, k: int) -> Iterable[str]:
    s = s.upper()
    for i in range(0, len(s) - k + 1):
        yield s[i:i + k]

def repeats_of_length(records, n: int):
    count = Counter()
    for r in records:
        count.update(iter_kmers(str(r.seq), n))
    if not count:
        return count, 0 , []
    top = count.most_common(1)[0][1]
    tops = sorted([k for k, c in count.items() if c == top])
    return count, top, tops

FASTA_PATH = "dna2.fasta"
FRAME = 1
N = 6
TARGET_ID = None

records = load_records(FASTA_PATH)

#Q1

print("QUESTION1")

print(count_records(records))

#Q2
print("\nQUESTION2")
lengths = sequence_lengths(records)
for sid in sorted(lengths):
    print( f"{sid}: {lengths[sid]}")
(max_len, longest), (min_len, shortest) = longest_shortest_ids(lengths)
print(f"longest: {longest}, {max_len}")
print(f"shortest: {shortest}, {min_len}")

#Q3

print("\n\nQUESTION 3")
for frame in (1,2,3):
    l, holders = global_longest_orfs(records, frame)
    if l == 0:
        print("NO ORFS found.")
    else:
        print(f" Frame {frame}: Longest ORF: {l}" )
        print("Sequence containing it:")
        for sid, starts in holders:
            print(f" - {sid}:{', '.join(map(str, starts))}")

if TARGET_ID:
    Lid, winners = longest_orfs_for_id(records, frame, TARGET_ID)
    print(f"\n    For sequence '{TARGET_ID}' in frame {FRAME}: longest ORF = {Lid}")
    if winners:
        print("    Start position(s): " + ", ".join(str(st) for (st, _, _) in winners))

#Q4
counts, top_count, top_kmers = repeats_of_length(records, N)
print(f"\nQ4) Repeats of length n={N}")
print(f"    Most frequent repeat count: {top_count}")
print(f"    Most frequent repeat(s): {', '.join(top_kmers[:10])}{' ...' if len(top_kmers)>10 else ''}")
print(f"    Total distinct repeats of length {N}: {len(counts)}")
'''
def read_fasta(filename):
    sequences = {}
    with open(filename, "r") as f:
        seq_id = None
        seq = []
        for line in f:
            line  = line.strip()
            if line.startswith(">"):
                if seq_id:
                    sequences[seq_id] = "".join(seq)
                seq_id = line[1:]
                seq = []
            else:
                seq.append(line)
        if seq_id:
            sequences[seq_id] = "".join(seq)
    return sequences

#question 1
def records_in_fasta(fasta):
    count = 0

    for head in fasta_dict:
        count+=1
    return count

fasta_dict = read_fasta("dna.example.fasta")

#question 1
print(records_in_fasta(fasta_dict))

#question 2
lengths = {seq_id: len(seq) for seq_id, seq in fasta_dict.items()}
max_len = max(lengths.values())
min_len = min(lengths.values())
longest = [seq_id for seq_id, l in lengths.items() if l == max_len]
shortest = [seq_id for seq_id, l in lengths.items() if l == min_len]

print(lengths)
print(longest[0], max_len)
print(shortest[0], min_len)


def find_orfs(seq, frame=1):

    FIND ORFs in a given sequence for the specified reading fram.
    Frame = 1, 2, or 3 (forward strand only)
    Returns a list of tuples: (start_pos, end_pos, orf_seq)

    seq = str(sequence).upper()
    orfs = []
    i = frame - 1 #shift for frame
    while i < len(seq) - 2:
        codon = seq[i:i+3]
        if codon == START_CODON:
            #potential ORF
            for j in range( i+3, len(seq)-2, 3):
                stop =seq[j:j+3]
                if stop in STOP_CODONS:
                    orfs.append((i+1, j+3, seq[i:j+3]))
                    break
        i +=3
    return orfs

'''