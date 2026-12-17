from pathlib import Path

import pandas as pd


ALL_CODE_COLUMNS = [
    'Run',
    'GridAoi',
    'IsCorrect',
    'Task',
    'Respondent',
    'Index',
    'SemanticCode',
]


def load_all_code(data_dir='data'):
    """Reassemble the human and MLLM source files and save all_code.csv."""
    data_dir = Path(data_dir)
    mllm_path = data_dir / 'mllm_code.csv'
    human_path = data_dir / 'human_code.csv'
    all_code_path = data_dir / 'all_code.csv'

    mllm = pd.read_csv(mllm_path)
    human = pd.read_csv(human_path)

    required_mllm_columns = (set(ALL_CODE_COLUMNS) - {'Respondent'}) | {'MLLM'}
    required_human_columns = (set(ALL_CODE_COLUMNS) - {'Respondent', 'Run'}) | {'Participant'}
    missing_mllm = required_mllm_columns - set(mllm.columns)
    missing_human = required_human_columns - set(human.columns)
    if missing_mllm or missing_human:
        raise ValueError(
            f'Invalid source CSV columns. Missing MLLM columns: {sorted(missing_mllm)}. '
            f'Missing human columns: {sorted(missing_human)}.'
        )

    mllm = mllm.rename(columns={'MLLM': 'Respondent'})
    human = human.rename(columns={'Participant': 'Run'}).copy()
    human['Respondent'] = 'human'

    all_code = pd.concat(
        [mllm[ALL_CODE_COLUMNS], human[ALL_CODE_COLUMNS]],
        ignore_index=True,
    )
    all_code.to_csv(all_code_path, index=False)
    return all_code
