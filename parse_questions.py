import zipfile
import xml.etree.ElementTree as ET
import re
import json

def parse_docx(filename):
    with zipfile.ZipFile(filename) as z:
        xml_content = z.read('word/document.xml')
        tree = ET.fromstring(xml_content)
        namespaces = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        
        paragraphs = []
        for p in tree.iterfind('.//w:p', namespaces):
            text = ''.join(node.text for node in p.iterfind('.//w:t', namespaces) if node.text).strip()
            if text:
                paragraphs.append(text)

    current_module = 'Tổng hợp'
    questions = []
    current_q = None
    q_global_index = 1

    for p in paragraphs:
        if re.match(r'^MODULE\s+\d+', p, re.IGNORECASE):
            current_module = p
            continue
        
        q_match = re.match(r'^Câu\s+(\d+)[:.]?\s*(.*)', p, re.IGNORECASE)
        if q_match:
            if current_q:
                questions.append(current_q)
            current_q = {
                'id': q_global_index,
                'doc_num': int(q_match.group(1)),
                'module': current_module,
                'question': q_match.group(2).strip() if q_match.group(2) else '',
                'options': {},
                'answer': None,
                'explanation': ''
            }
            q_global_index += 1
            continue
        
        opt_match = re.match(r'^([A-D])[\).\s]\s*(.*)', p)
        if opt_match and current_q:
            current_q['options'][opt_match.group(1)] = opt_match.group(2).strip()
            continue
            
        ans_match = re.search(r'Đáp án\s*[:\s]*([A-D])', p, re.IGNORECASE)
        if ans_match and current_q:
            current_q['answer'] = ans_match.group(1).upper()
            continue
            
        if current_q:
            if not current_q['options']:
                current_q['question'] = (current_q['question'] + ' ' + p).strip()
            elif current_q['options'] and not current_q['answer']:
                last_opt = list(current_q['options'].keys())[-1]
                current_q['options'][last_opt] = (current_q['options'][last_opt] + ' ' + p).strip()
            else:
                current_q['explanation'] = (current_q['explanation'] + ' ' + p).strip()

    if current_q:
        questions.append(current_q)

    return questions

if __name__ == '__main__':
    questions = parse_docx('Tai_lieu_on_tap_DHKS.docx')
    print(f'Total questions: {len(questions)}')
    
    # Check consistency
    for q in questions:
        opt_keys = sorted(list(q['options'].keys()))
        if opt_keys != ['A', 'B', 'C', 'D']:
            print(f"Warning: Q#{q['id']} (Câu {q['doc_num']}) in {q['module']} has options {opt_keys}")
        if not q['answer']:
            print(f"Warning: Q#{q['id']} (Câu {q['doc_num']}) has no answer")
        if not q['question']:
            print(f"Warning: Q#{q['id']} (Câu {q['doc_num']}) has empty question")
            
    with open('questions.json', 'w', encoding='utf-8') as f:
        json.dump(questions, f, ensure_ascii=False, indent=2)
    print('Saved to questions.json')
