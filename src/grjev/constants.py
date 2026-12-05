"""Every constant in the project: paths, URLs, hashes, model names, seeds and thresholds."""

from fractions import Fraction
from pathlib import Path

# The package is installed in editable mode, so this file sits in <repo>/src/grjev/.
REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "data"
RESULTS_DIR = REPO_ROOT / "results"

HTTP_TIMEOUT_SECONDS = 60.0
GITHUB_RAW_URL = "https://raw.githubusercontent.com"
HUGGINGFACE_URL = "https://huggingface.co"

JEV_URL = "https://api.typesafe.ai/v1/systemone"
JEV_MODEL = "jev-1.13.0"
JEV_KEY_ENV = "TYPESAFE_API_KEY"
JEV_MAX_OPTIONS = 255
# Rate limited, unavailable and overloaded. TypeSafe asks for a retry with backoff on these.
JEV_RETRY_STATUSES = (429, 503, 529)
JEV_MAX_ATTEMPTS = 5
JEV_BACKOFF_SECONDS = 2.0
JEV_CACHE_DIR = DATA_DIR / "cache" / "jev"
# Rushab's limit on the number of Jev calls. A run that would pass it does not start. Raise it only on his instruction.
# Raised from 100 to 360 on 2026-10-05 for the first subset, to 651 on 2026-10-06 for the 300 calls of the wording
# subset on StableToolBench, to 710 the same day for the 59 calls of the growth subset of 50 queries, and to 760 the
# same day for the 50 calls of the reworded subset of the same 50 queries. Raised to 1,110 on 2026-10-06 for a second
# run of the 300 requests of the wording subset and for 50 calls of the reworded subset with only the rewordings listed.
# Raised to 1,160 on 2026-10-07 for 50 calls of the reworded subset with the rewordings in a seeded order, and to
# 1,210 the same day for the 50 calls of the rotated subset. Raised to 1,510 on 2026-10-07 for MetaTool: a second run of
# the 250 requests of the position subset, and the 50 calls of the rotated subset. Raised to 1,511 the same day for one
# request that lists one API five times, and to 1,512 for a second such request. Raised to 1,612 the same day for the
# copied subsets of MetaTool and StableToolBench, 50 calls each, and to 1,662 for the 50 calls of the absent subset of
# MetaTool, to 1,712 for the 50 calls of its absent_random subset, and to 1,762 for the 50 calls of its unrelated
# subset. Raised to 1,962 on 2026-10-08 for four subsets of MMLU with 50 calls each: own, copied, unrelated and
# absent_random. Raised to 2,012 the same day for the 50 calls of the absent subset of MMLU. Raised to 5,000 on
# 2026-10-09 on Rushab's instruction ("increase jev limit to 5k"), when single HotpotQA questions needed Jev calls.
# Raised to 42,000 on 2026-10-11 for the runs on every example, which need 39,512: 2,723 saved calls and 36,789 new
# ones. Claude Code proposed 42,000, and Rushab answered "you can cal jev". Raised to 51,839 on 2026-10-12 for the
# 12,981 calls of the replaced run on mmlu_na, with 38,858 calls saved. Rushab: "increase man for jev no worries".
# Raised to 52,336 on 2026-10-14 for the 497 calls of the yes/no run on MetaTool multi_tool, with 51,817 calls saved.
# Rushab: "increase jev limit". Raised to 53,247 on 2026-10-18 for the 921 new calls of the yes/no run on the 1,000
# HotpotQA questions of the copied run, with 52,326 calls saved. Rushab: "go for it". Raised to 53,277 on 2026-10-19 for
# 30 calls that send 10 copied lists per dataset with random IDs as names, with 53,247 calls saved. Rushab: "send it".
# Raised to 58,386 the same day for the 5,109 new calls of every copied list of MetaTool, HotpotQA and ECtHR with random
# IDs as names, with 53,277 calls saved. Rushab: "run it now. increase eve limit as requeires".
# Raised to 68,386 on 2026-10-21 for ChaosNLI, with 58,386 calls saved. Rushab: "Rais ejev limit by 10k".
# Raised to 78,386 the same day for the 4,645 calls of the "own" runs on every ChaosNLI example, with 58,486 calls
# saved. Rushab: "just go. increase jev budget by 10000".
# Raised by 100,000 on 2026-10-22, by Rushab, for the "mixed" experiment.
JEV_CALL_LIMIT = 178386
# Requests sent to Jev at the same time. TypeSafe allows 80 requests per second.
JEV_WORKERS = 8

# Vercel AI Gateway serves other decision models through an API with the request and response of TypeSafe's.
GATEWAY_URL = "https://ai-gateway.vercel.sh/typesafe/v1/systemone"
GATEWAY_KEY_ENV = "VERCEL_GATEWAY_API_KEY"
GATEWAY_CACHE_DIR = DATA_DIR / "cache" / "gateway"
LAYA_MODEL = "convaiinnovations/laya"
D1_MODEL = "liquid/d1"
LUNA_MODEL = "openai/gpt-6-luna-decisions"
# The gateway takes no version of these models. A saved response holds the model name that the gateway returns.
GATEWAY_MODELS = (LAYA_MODEL, D1_MODEL, LUNA_MODEL)
# The name of a gateway model in the name of its results folders.
RESULTS_MODEL_NAMES = {LAYA_MODEL: "laya", D1_MODEL: "d1", LUNA_MODEL: "gpt-6-luna-decisions"}
# The name of a model in a document.
MODEL_TITLES = {JEV_MODEL: "Jev", LAYA_MODEL: "Laya", D1_MODEL: "Liquid d1", LUNA_MODEL: "GPT-6 Luna Decisions"}
# The colour of a model in a chart. The three colours of the report were checked on 2026-10-11 against the six
# checks of a categorical palette on a white page, for colour-blind readers too.
MODEL_COLORS = {JEV_MODEL: "#2a78d6", D1_MODEL: "#eb6834", LUNA_MODEL: "#1baf7a", LAYA_MODEL: "#8a6fd1"}
# Laya on the gateway rejects a request when one of its tool lists is too long for the model, with one of these
# statuses. Each list goes to Laya in a request of its own, and a rejected list is saved as rejected. On 2026-10-08
# Laya answered a list of 16 APIs with descriptions (463 input tokens) and rejected the same list with 20.
ONE_LIST_MODELS = (LAYA_MODEL,)
REJECTED_STATUSES = (413, 422)
# Prices on https://ai-gateway.vercel.sh/v1/models on 2026-10-08. Laya is free there through 2026-10-31.
DOLLARS_PER_MILLION_INPUT_TOKENS = {JEV_MODEL: 0.042, LAYA_MODEL: 0.0, D1_MODEL: 0.04, LUNA_MODEL: 0.10}
# The candidates of one request hold at most this many characters. The largest request of the 2026-10-05 subset had
# 38,701 input tokens. Jev accepts 64,000 tokens per request.
JEV_REQUEST_CHARACTERS = 120_000
# A run logs its progress after this many answered requests.
PROGRESS_EVERY = 500

CLAUDE_CACHE_DIR = DATA_DIR / "cache" / "claude"
CLAUDE_TIMEOUT_SECONDS = 300
CLAUDE_CLI_VERSION = "2.1.289"
# Sonnet 5 and Opus 5 can run with thinking switched off completely.
CLAUDE_MODELS = ("claude-sonnet-5", "claude-opus-5")
# Print mode with no tools, MCP servers, skills, settings files or saved session.
CLAUDE_ARGS = (
    "-p",
    "--output-format",
    "json",
    "--effort",
    "low",
    "--safe-mode",
    "--tools",
    "",
    "--strict-mcp-config",
    "--disable-slash-commands",
    "--setting-sources",
    "",
    "--no-session-persistence",
)
# Switches thinking off.
CLAUDE_ENV = {"MAX_THINKING_TOKENS": "0"}
# The CLI runs from an empty folder outside the repo, so it finds no project files. Claude Code shows this path to
# the model, so the name says nothing about the study and is the same on every machine.
CLAUDE_WORK_DIR = Path("/tmp/workdir")
# The only variables of our environment that the CLI receives: enough to find the program and its sign-in. Anything
# else, such as CLAUDE_CODE_EFFORT_LEVEL or ANTHROPIC_BASE_URL, could change a call without changing its hash.
CLAUDE_INHERITED_VARS = ("PATH", "HOME", "USER", "TMPDIR", "LANG")

METATOOL_COMMIT = "35e81bb7576826e980c80fed8f8c0a2b4a1e6fbb"
METATOOL_BASE_URL = f"{GITHUB_RAW_URL}/HowieHwong/MetaTool/{METATOOL_COMMIT}/"
METATOOL_RAW_DIR = DATA_DIR / "metatool" / "raw"
# Every file under dataset/ at METATOOL_COMMIT, with its SHA-256.
METATOOL_SHA256 = {
    "dataset/big_tool_des.json": "dcb6b4d2586acaa697d40ac710ceed2c201487b0eb2ea2651f56025bfabc7f5a",
    "dataset/data/all_clean_data.csv": "cf2eb0474396677530931def51012da4e88f9f34f655332f04177b2054101baf",
    "dataset/data/multi_tool_query_golden.json": "ef37d10a8cb5b41435d6ea3ae29819afdb8d6db0852268830e5ee77259507f51",
    "dataset/plugin_des.json": "c446ade5acfb8e16c477124250665021e63b11bf6cb232db04fc9ba6bed0389a",
    "dataset/plugin_info.json": "864bf25bd5494feca861acb98f69d260f212d9c098a2dc68b4b2ee357d6fb2f5",
    "dataset/scenario/Finance Staff.json": "07c202f9ea9e8ec6d7df12b71e6c2c6ad4e932dd1de9a50202ae039236cb12c5",
    "dataset/scenario/Housewife.json": "c800e52e65e6a98a4259012959aaf13cdbb8902d90046ca3d6f2971746ab46a7",
    "dataset/scenario/Software Engineer.json": "c30b5efc174facf767567560d7d192138711a102800f14149f27764ed8514844",
    "dataset/scenario/Students.json": "6d997bbd0749c663d1239631277ac6cc51e0159dd83f363984f52cdb4c5f357f",
    "dataset/scenario/TopTool_top10.json": "9fc922c4a9277c34d88f45e7a17b1b68cbcfbe0bdc7a139f287ab92b66a8b264",
    "dataset/scenario/TopTool_top15.json": "54e8193bf4fd54397d1cf67fcadc99b1d463779225dd606fd7cf93ebe1e8b02d",
    "dataset/scenario/TopTool_top5.json": "23b95a4b43bbbc8e66aba11c7dd54fa62255471d500833c105d3227bcd6dac7e",
    "dataset/scenario/artists&designers.json": "c1d40d924632b63b258a69102c8a8f0b260001dfc8d62a759db5d14411a97302",
    "dataset/scenario/elders.json": "98cf8ecec235e081f70a6f285103090aeab983666338101a4e10cab307b19387",
    "dataset/tmp_dataset/Task1.json": "3b5966d92acb28be4e61c877d9b9c2d4b42a0fe720b925db432bf82441ceefac",
    "dataset/tmp_dataset/Task2-Subtask1.json": "618e882d3d443e11b5c6fb2c983057004c0b3d67056a56c82e8afccba1773ad6",
    "dataset/tmp_dataset/Task2-Subtask2.json": "0720e711f864210c1a2dd1de5ae54bf9c65eaefd160d89c58c6e88fe93689ef5",
    "dataset/tmp_dataset/Task2-Subtask3.json": "f893730a94cc6342d4171f4eb7187277fc7cc4a218b9060668039cab069f4a75",
    "dataset/tmp_dataset/Task2-Subtask4.json": "d7851cee10048f9d650b15f795c50daf097abb2ef4b893f9bb45abfedea0ea63",
    "dataset/tool_embedding.pkl": "177ac60c75de27ffd32c48fb550e5e948084876ebbc95c2458a098f4442d3dd7",
}

STABLETOOLBENCH_COMMIT = "aa4ed9f4737ad98bd706663f01d63623c3427812"
STABLETOOLBENCH_BASE_URL = (
    f"{GITHUB_RAW_URL}/THUNLP-MT/StableToolBench/{STABLETOOLBENCH_COMMIT}/solvable_queries/test_instruction/"
)
STABLETOOLBENCH_RAW_DIR = DATA_DIR / "stabletoolbench" / "raw"
# The six test files of solvable ToolBench queries at STABLETOOLBENCH_COMMIT, with their SHA-256.
STABLETOOLBENCH_SHA256 = {
    "G1_category.json": "123cb9073c8b6e6473df91c8a51170277087e1c263eba2eb6077170edbe849c3",
    "G1_instruction.json": "500aa0105ed451538448f6ea04f10661536b013f3e1a293840fe401688160e7c",
    "G1_tool.json": "05d0c180bbec9d060fd267cc79399bda05beddd0a6d0de68b5488926a9029a1a",
    "G2_category.json": "71e18112f7940934f159d623b1c2b4740b1b4dc58a0b596c63b8151abbf8267e",
    "G2_instruction.json": "82d569cd0fc8fc742a15a3011fb5cd6a8b11e0a5b344c884602347439f43cad7",
    "G3_instruction.json": "f923d1a9452646bd1a415b266117d90675d0f8fc04cf014db58d3cd78c25634f",
}

# MMLU (Hendrycks et al., 2021), from the Hugging Face dataset cais/mmlu at this revision.
MMLU_REVISION = "c30699e8356da336a370243923dbaf21066bb9fe"
MMLU_BASE_URL = f"{HUGGINGFACE_URL}/datasets/cais/mmlu/resolve/{MMLU_REVISION}/"
MMLU_RAW_DIR = DATA_DIR / "mmlu" / "raw"
# The test questions of all 57 subjects in one file.
MMLU_RAW_FILE = "all/test-00000-of-00001.parquet"
MMLU_SHA256 = {MMLU_RAW_FILE: "74a41822ce7d3def56e1682f958469c04642a5336a5ce912fa375fdb90fb25d7"}

# HotpotQA (Yang et al., 2018), distractor setting, from the Hugging Face dataset hotpotqa/hotpot_qa at this revision.
HOTPOTQA_REVISION = "1908d6afbbead072334abe2965f91bd2709910ab"
HOTPOTQA_BASE_URL = f"{HUGGINGFACE_URL}/datasets/hotpotqa/hotpot_qa/resolve/{HOTPOTQA_REVISION}/"
HOTPOTQA_RAW_DIR = DATA_DIR / "hotpotqa" / "raw"
HOTPOTQA_RAW_FILE = "distractor/validation-00000-of-00001.parquet"
HOTPOTQA_SHA256 = {HOTPOTQA_RAW_FILE: "c20b638ca82b21d04fe12e14ff417ad05153d4d215a65de54497fca4e972f7c6"}

# ECtHR Task A of LexGLUE (Chalkidis et al., 2022), from the Hugging Face dataset coastalcph/lex_glue at this revision.
ECTHR_REVISION = "c23fdff1a6bf74e0e1a71cb86f1e781d37da888c"
ECTHR_BASE_URL = f"{HUGGINGFACE_URL}/datasets/coastalcph/lex_glue/resolve/{ECTHR_REVISION}/"
ECTHR_RAW_DIR = DATA_DIR / "ecthr" / "raw"
ECTHR_RAW_FILE = "ecthr_a/test-00000-of-00001.parquet"
ECTHR_SHA256 = {ECTHR_RAW_FILE: "e306383d3ffd3baec21ba7419c03a9d2273f1c0946cf2d5512cf98c81d1a3f8b"}

# ChaosNLI (Nie, Zhou and Bansal, 2020), 100 new labels for each of 1,514 SNLI, 1,599 MNLI matched and 1,532 alphaNLI
# development examples, from the Hugging Face dataset earino/chaosnli at this revision. That dataset is a copy of the
# files of the ChaosNLI repository, whose Dropbox link returned a web page instead of the file on 2026-10-21.
CHAOSNLI_REVISION = "bf8d66a1d3434ac8b90ffc392b1b5e44bdf7e439"
CHAOSNLI_BASE_URL = f"{HUGGINGFACE_URL}/datasets/earino/chaosnli/resolve/{CHAOSNLI_REVISION}/"
CHAOSNLI_RAW_DIR = DATA_DIR / "chaosnli" / "raw"
CHAOSNLI_ALPHA_RAW_FILE = "raw/chaosNLI_alphanli.jsonl"
CHAOSNLI_SHA256 = {
    "raw/chaosNLI_snli.jsonl": "99f9015ddda7d85f66a087452bc30d53974314fe27e7d589e2f41ad44bd509c1",
    "raw/chaosNLI_mnli_m.jsonl": "8eb49b589488e7b1a9ec95fb8a864bd50f0509b4f808eed0aed3f8167617664d",
    CHAOSNLI_ALPHA_RAW_FILE: "f55817ecc11a02ba3030cd7d2c567d23843456809020723abad53f4fde024c9e",
}

BFCL_COMMIT = "6ea57973c7a6097fd7c5915698c54c17c5b1b6c8"
BFCL_BASE_URL = (
    f"{GITHUB_RAW_URL}/ShishirPatil/gorilla/{BFCL_COMMIT}/berkeley-function-call-leaderboard/bfcl_eval/data/"
)
BFCL_RAW_DIR = DATA_DIR / "bfcl" / "raw"
# The folders, next to the test files, of the ground-truth files and of the function definition files.
BFCL_ANSWER_DIR = "possible_answer"
BFCL_FUNC_DOC_DIR = "multi_turn_func_doc"
# The 20 BFCL v4 test files at BFCL_COMMIT, with their SHA-256.
BFCL_TEST_SHA256 = {
    "BFCL_v4_format_sensitivity.json": "1e7ebd0ec441198d3f7d3b60be73d0c9eba54094d2c3731b830f5da7a2c63c19",
    "BFCL_v4_irrelevance.json": "2b6ed4c2e992cdcf5f1678a701851f944bef7550ee026ed1ddb89efed5be01a6",
    "BFCL_v4_live_irrelevance.json": "6559fda2beaceb609a2cd2e504c65b4a56cb448e1ef88fddfd199e163d163349",
    "BFCL_v4_live_multiple.json": "fd8ccfad4d911420d0e3341dbe2fff77d1d341da934248b9bb2bda24ab3a10c8",
    "BFCL_v4_live_parallel.json": "6c26e9fdc3350cf596e6d1ea9c179cbff834761bccf562f4141ed29a839ca421",
    "BFCL_v4_live_parallel_multiple.json": "21d4b9319c1faac431e22757b367ea28917fe467364c3a4b17f16ec06d4f6e79",
    "BFCL_v4_live_relevance.json": "e03f9e241657a137cba48a89ee12f47bf3fcb7e4f6274263e9c699a0c974203a",
    "BFCL_v4_live_simple.json": "1af2ac87dca47556db7b7e37e51e28b459a38b594e3c7b3c792b4903598ca0c4",
    "BFCL_v4_memory.json": "40fc21d4528af53c6b44204def89e81515d0101654229e2c2e82bbf5f047b14f",
    "BFCL_v4_multi_turn_base.json": "1a21a995d06fd6f20ba55de7bced30ef953ec35e998f502ec2ecf4d66ef1c43a",
    "BFCL_v4_multi_turn_long_context.json": "78c3268c5cc8e97c0f4ec6c811b3b9a2bba14323b1830b7a874b06d822749324",
    "BFCL_v4_multi_turn_miss_func.json": "87d28ce10e37d864b72de85d5732eef2a867b241d6c1c99b4ae682c9e3ea921c",
    "BFCL_v4_multi_turn_miss_param.json": "f0c66dda3795f5f53e3e1c0cc8ba0246b6761c8f58bdba8317203bf451ab8838",
    "BFCL_v4_multiple.json": "aef168155ebd74b7ac2401198b201343bc7d16d7a3d7e0d4e6d8ee82c6969b2a",
    "BFCL_v4_parallel.json": "19f51a82eff42e5d62541aa500115a056eb78f437c2ba1f10415fd7c8e5dda84",
    "BFCL_v4_parallel_multiple.json": "8863ea8433239f55c5f016154cf0830853c89f693c6ea270396a2fa121960579",
    "BFCL_v4_simple_java.json": "13d2303a125b08754f0e41995b9273b5005fa8ed8ebfaa24ef53b4d83c4b5c6e",
    "BFCL_v4_simple_javascript.json": "329e67fedf79a6243d93dbda4b388d12bd2d31f1f2163d92cb6ef676d1764f44",
    "BFCL_v4_simple_python.json": "82dd63ba502eb2520c6b5d1d9a5c4b590e03ff261565175561f6228a367d1991",
    "BFCL_v4_web_search.json": "6fc41d96d003dc849028966a782923560d2fc127ed2088aa967f06daaafa4268",
}
# The 16 ground-truth files in possible_answer/, named after the test files they belong to.
BFCL_ANSWER_SHA256 = {
    "BFCL_v4_live_multiple.json": "97e90d59c5bd76c55a2920ce93e5566e9046307d3f558578f085f9d3a56c3084",
    "BFCL_v4_live_parallel.json": "8a9f189ff0e832ebbbbdade1fd95a7dbcc67406e9177df3f0aad76f59ab00350",
    "BFCL_v4_live_parallel_multiple.json": "f5b5f360556c5feb51db46fb9f56ee4b304f4b45b161599bbb14161c98a2873f",
    "BFCL_v4_live_simple.json": "fec9cfa9744a936f9126981e85a2023da1e63e273eafebc81923a1162fad70ce",
    "BFCL_v4_memory.json": "2355cf8d842f94af6bcb7bfa6ad2f9e472bc6d825d6ecd45702cfc41e27d7e5d",
    "BFCL_v4_multi_turn_base.json": "1fee67823b317571649177dd89d63969feaae4e810cc7448ee55ba797fb7c8fc",
    "BFCL_v4_multi_turn_long_context.json": "e82aa0e839c39d23c64a05834f7ae024d7c9738ec21738ecee78dc876e3d0d18",
    "BFCL_v4_multi_turn_miss_func.json": "69e679b806d1c871b05393a4b95583bb973248e5b8d96c2d7f4ca05e29fc32e6",
    "BFCL_v4_multi_turn_miss_param.json": "59c442901779e2c31c33abcd566d032e03736e5ad8069de2fe05489873046ecf",
    "BFCL_v4_multiple.json": "244e00ce9395df948bcafc7bee64e8f9c87ef70887587d83cae45b13699f3047",
    "BFCL_v4_parallel.json": "8a6aa19c1adddc6a5a2f7e40f9dbf30cc7e95815e7b830c90589ab318229e0f0",
    "BFCL_v4_parallel_multiple.json": "5ebf24f458c1f16300c05505d83d6f0a1b68b79be273a033febd0d4f840507e3",
    "BFCL_v4_simple_java.json": "78f25616084044fa05bbfcee68e03f6ececb222bdd5cb3b7783a675fb3366e35",
    "BFCL_v4_simple_javascript.json": "e2f9f2e51d88e0c8056ffbf1a3dd3d02eb032532d2b5d98c9cc9003385bdd56b",
    "BFCL_v4_simple_python.json": "90cd5bc653690ee8e459b5b3f3fc9458606f7f3fcbf795bb51b7dc581f8c86dc",
    "BFCL_v4_web_search.json": "771cab45fdad5744563456801d4623a42c5a358f10514b9b9105d2f6052b4999",
}
# The 12 function definition files in multi_turn_func_doc/, used by the multi-turn and agentic test files.
BFCL_FUNC_DOC_SHA256 = {
    "gorilla_file_system.json": "c4c1b741c71e2a17c97a5dc9c4a91d89978c4eaece56494d14272d5df6c650e9",
    "math_api.json": "83fa31708c89442bdcf12ac4dfbe3be8663ec9183a1b1524a9fda98164bc7e0b",
    "memory_kv.json": "96480cd9cbd3d4a34cd8f78879bc6622731768a26e080f7a34782e36e3402287",
    "memory_rec_sum.json": "4ceff946df00983c7f0b95d1b70ae402247f3312fb898bac9ecfa1de52f5a783",
    "memory_vector.json": "917908ca99fdd01e203274b7ec6eb2347fa91d57f3c6341e20945cc9c9d746cf",
    "message_api.json": "4d58ea933a5d2b280d7a52366617fb47fecd333d7b0e08e724db6fa12fb5f847",
    "posting_api.json": "87f9fc404a06e4107d7c366f1399c596440e84c16cb119faf374b2f532d86e8b",
    "ticket_api.json": "31324e0380782664fe82ba05bd23517808ad55692b45a5fe7c3d4d395fe4f0f8",
    "trading_bot.json": "1a7933fd8f0cb8fbec38aeae05cb8c24132747cad4904fe1c13ac3d01fc22c2d",
    "travel_booking.json": "f17b950c13adddf41d0848077df58788252e4c2e7cad5cfa71c8c4bf04f57b26",
    "vehicle_control.json": "0c8a66292844874ef7b168f343bc394d8615d2d9e1f4387999a9ee23011eac78",
    "web_search.json": "61fcee411e35f7ff67415e18cd67276615cf06e1c8841a683d2d997dbb46eac5",
}
BFCL_SHA256 = (
    BFCL_TEST_SHA256
    | {f"{BFCL_ANSWER_DIR}/{name}": sha256 for name, sha256 in BFCL_ANSWER_SHA256.items()}
    | {f"{BFCL_FUNC_DOC_DIR}/{name}": sha256 for name, sha256 in BFCL_FUNC_DOC_SHA256.items()}
)

METATOOL_PROCESSED_DIR = DATA_DIR / "metatool" / "processed"
METATOOL_TOOLS_FILE = "dataset/plugin_des.json"
# Name of each MetaTool test file in the processed data, and its path in the raw download.
METATOOL_TEST_FILES = {
    "similar_tools": "dataset/tmp_dataset/Task2-Subtask1.json",
    "scenario": "dataset/tmp_dataset/Task2-Subtask2.json",
    "reliability": "dataset/tmp_dataset/Task2-Subtask3.json",
    "multi_tool": "dataset/tmp_dataset/Task2-Subtask4.json",
    "tool_awareness": "dataset/tmp_dataset/Task1.json",
}
# One line of the numbered tool list in a MetaTool prompt: the number and the tool name.
METATOOL_TOOL_LINE = r"^(\d+)\. tool name: (.*?), tool description: "

STABLETOOLBENCH_PROCESSED_DIR = DATA_DIR / "stabletoolbench" / "processed"
# The six test files, named as in the raw download without ".json", in the order the dashboard shows them.
STABLETOOLBENCH_TEST_FILES = (
    "G1_instruction",
    "G1_tool",
    "G1_category",
    "G2_instruction",
    "G2_category",
    "G3_instruction",
)

BFCL_PROCESSED_DIR = DATA_DIR / "bfcl" / "processed"

MMLU_PROCESSED_DIR = DATA_DIR / "mmlu" / "processed"
# The processed file with every test question, and the one with the questions whose choices can be moved, copied and
# replaced: the 4 choices differ, and none refers to another choice.
MMLU_TEST_FILE = "test"
MMLU_STANDALONE_FILE = "test_standalone"
MMLU_TEST_FILES = (MMLU_TEST_FILE, MMLU_STANDALONE_FILE)
# A choice that matches this pattern, with upper and lower case taken as the same, refers to other choices.
MMLU_REFERRING_CHOICE = (
    r"\b(none|all|both|neither|either) of (the|these)|\b(above|the other)\b|^(I|II|III|IV)\b"
    r"|\b(A|B|C|D) and (A|B|C|D)\b"
)
# MMLU in the protocol of Tam et al. (2025), kept as a dataset of its own: the test questions outside the subject that
# the paper leaves out, with 4 different choices and no choice that already says "none of the above". The paper also
# keeps only the questions that it labels as suited to "None of the above". It does not publish these labels.
MMLU_NA_PROCESSED_DIR = DATA_DIR / "mmlu_na" / "processed"
MMLU_NA_EXCLUDED_SUBJECT = "moral_scenarios"
MMLU_NONE_NAME = "None of the above"
HOTPOTQA_PROCESSED_DIR = DATA_DIR / "hotpotqa" / "processed"
# The processed file with every validation question, and the one with the questions that have 10 passages.
HOTPOTQA_TEST_FILE = "validation"
HOTPOTQA_TEN_FILE = "validation_ten"
HOTPOTQA_TEST_FILES = (HOTPOTQA_TEST_FILE, HOTPOTQA_TEN_FILE)
HOTPOTQA_PASSAGES = 10

# Support tickets for the team question of TypeSafe's documentation of the Choice question. The file holds TypeSafe's
# example request with its documented answer, and issues that Claude Opus 5.5 wrote for the three teams of that
# question. No file is downloaded for this dataset.
TICKETS_FILE = Path(__file__).parent / "stimuli" / "tickets.json"
TICKETS_PROCESSED_DIR = DATA_DIR / "tickets" / "processed"
# Requests written for the paper, one file each: the example a request comes from, what was changed in it, and the
# request without its model. `scripts/run/written_request.py` sends one.
WRITTEN_REQUESTS_DIR = REPO_ROOT / "scripts" / "run" / "requests"
# The processed files: tickets with two issues for two teams in both orders, the same issues one per ticket, and the
# ticket of TypeSafe's example, which names an issue for each of the three teams.
TICKETS_TWO_FILE = "two_issues"
TICKETS_ONE_FILE = "one_issue"
TICKETS_EXAMPLE_FILE = "typesafe_example"
TICKETS_TEST_FILES = (TICKETS_TWO_FILE, TICKETS_ONE_FILE, TICKETS_EXAMPLE_FILE)
# TypeSafe's example code notifies a second team whose probability is above this value.
SECOND_TEAM_PROBABILITY = 0.25
# The second correct option is renormalised on the examples whose options other than the top correct one hold at
# least this probability. Jev and GPT-6 Luna Decisions return probabilities with 2 decimals, and a smaller
# remainder is within a few rounding steps of 0.01.
RENORMALISED_REST = 0.1

CHAOSNLI_PROCESSED_DIR = DATA_DIR / "chaosnli" / "processed"
CHAOSNLI_ALPHA_PROCESSED_DIR = DATA_DIR / "chaosnli_alpha" / "processed"
# The processed SNLI and MNLI files of ChaosNLI, by the raw file of each.
CHAOSNLI_NLI_FILES = {"snli": "raw/chaosNLI_snli.jsonl", "mnli_m": "raw/chaosNLI_mnli_m.jsonl"}
CHAOSNLI_ALPHA_FILE = "alphanli"
# The 3 labels of SNLI and MNLI: the code of ChaosNLI, the name sent to the model, and a description in the words of
# the MNLI prompt to the annotators who wrote the hypotheses (Williams et al., 2018, Figure 1).
CHAOSNLI_LABELS = (
    ("e", "entailment", "The hypothesis is definitely correct about the situation or event in the premise."),
    ("n", "neutral", "The hypothesis might be correct about the situation or event in the premise."),
    ("c", "contradiction", "The hypothesis is definitely incorrect about the situation or event in the premise."),
)

ECTHR_PROCESSED_DIR = DATA_DIR / "ecthr" / "processed"
# The processed file with every test case, and the one with the cases that have a violated article.
ECTHR_TEST_FILE = "test"
ECTHR_VIOLATED_FILE = "test_violated"
ECTHR_TEST_FILES = (ECTHR_TEST_FILE, ECTHR_VIOLATED_FILE)
# The 10 articles of the European Convention on Human Rights that a case is labelled with, in the order of the label
# numbers of LexGLUE, each with its title in the Convention.
ECTHR_ARTICLES = (
    ("Article 2", "Right to life"),
    ("Article 3", "Prohibition of torture"),
    ("Article 5", "Right to liberty and security"),
    ("Article 6", "Right to a fair trial"),
    ("Article 8", "Right to respect for private and family life"),
    ("Article 9", "Freedom of thought, conscience and religion"),
    ("Article 10", "Freedom of expression"),
    ("Article 11", "Freedom of assembly and association"),
    ("Article 14", "Prohibition of discrimination"),
    ("Article 1 of Protocol 1", "Protection of property"),
)
# A raw test file is named BFCL_FILE_PREFIX, the test file's name and ".json". Its ground truth has the same file
# name in the folder BFCL_ANSWER_DIR.
BFCL_FILE_PREFIX = "BFCL_v4_"
# A single-turn file whose correct output has no call, and the one that accepts any call. Neither kind has a
# ground-truth file.
BFCL_NO_CALL_FILES = ("irrelevance", "live_irrelevance")
BFCL_ANY_CALL_FILES = ("live_relevance",)
BFCL_SINGLE_TURN_FILES = (
    "simple_python",
    "simple_java",
    "simple_javascript",
    "multiple",
    "parallel",
    "parallel_multiple",
    "irrelevance",
    "live_simple",
    "live_multiple",
    "live_parallel",
    "live_parallel_multiple",
    "live_irrelevance",
    "live_relevance",
)
BFCL_MULTI_TURN_FILES = (
    "multi_turn_base",
    "multi_turn_miss_func",
    "multi_turn_miss_param",
    "multi_turn_long_context",
)
# The two agentic files. Their answers are text, and a row names API classes instead of listing functions.
BFCL_WEB_SEARCH_FILE = "web_search"
BFCL_MEMORY_FILE = "memory"
# Every test file that has examples, in the order the dashboard shows them. format_sensitivity lists ids of examples
# in other files.
BFCL_TEST_FILES = (*BFCL_SINGLE_TURN_FILES, *BFCL_MULTI_TURN_FILES, BFCL_WEB_SEARCH_FILE, BFCL_MEMORY_FILE)
# API class named by a multi-turn or web search row -> the file in BFCL_FUNC_DOC_DIR that defines its functions.
BFCL_CLASS_DOCS = {
    "GorillaFileSystem": "gorilla_file_system.json",
    "MathAPI": "math_api.json",
    "MessageAPI": "message_api.json",
    "TwitterAPI": "posting_api.json",
    "TicketAPI": "ticket_api.json",
    "TradingBot": "trading_bot.json",
    "TravelAPI": "travel_booking.json",
    "VehicleControlAPI": "vehicle_control.json",
    "WebSearchAPI": "web_search.json",
}
# BFCL runs a memory row once on each memory backend. Backend -> the file in BFCL_FUNC_DOC_DIR with its functions.
BFCL_MEMORY_DOCS = {"kv": "memory_kv.json", "vector": "memory_vector.json", "rec_sum": "memory_rec_sum.json"}
# Where a model that only selects could take a parameter value from, in the order the sources are tried. A value
# with none of them is "other".
BFCL_VALUE_SOURCES = ("query", "boolean", "schema", "left_out", "description", "other")
# The names BFCL's function definitions use for the true-or-false type, in lower case.
BFCL_BOOLEAN_TYPES = ("boolean", "bool")

# Experiment -> dataset -> the test files it sends, in order. "position" sends every example in the released order and
# with its correct tools at each placement. "length" sends each different one-tool query with lists of several lengths.
# "wording" sends every example with one tool list and each wording of the instruction for several correct tools.
# "growth" sends every example with its tool list and with random other tools added up to several list lengths.
# "reworded" sends every example with a list that holds only rewordings of one of its correct tools.
# "rotated" sends that list in every rotation of the order in which the rewordings are written.
# "copied" sends every example with a list of copies of one of its correct tools, in every rotation. "copied_spaced"
# does the same with copies whose names differ only by extra spaces, as the copied runs of 2026-10-11 did. Their
# results folders say "copied".
# "absent" sends every example with a list that has no correct tool: other tools of the example and "None", in every
# rotation. "absent_random" does the same with random tools of the dataset that are not in the list of the example.
# "unrelated" sends every example with a list of such random tools and without "None", in every rotation.
# "own" sends every example with its own list in every rotation.
# The MetaTool test files whose examples have a correct tool to reword.
METATOOL_REWORDED_FILES = ("similar_tools", "scenario", "multi_tool")
COPIED_TEST_FILES = {
    "metatool": METATOOL_REWORDED_FILES,
    "stabletoolbench": STABLETOOLBENCH_TEST_FILES,
    "mmlu": (MMLU_STANDALONE_FILE,),
    "hotpotqa": (HOTPOTQA_TEN_FILE,),
    "ecthr": (ECTHR_VIOLATED_FILE,),
}
EXPERIMENT_TEST_FILES: dict[str, dict[str, tuple[str, ...]]] = {
    "position": {"metatool": ("similar_tools", "scenario", "multi_tool", "reliability")},
    "length": {"metatool": ("similar_tools", "scenario")},
    "wording": {"stabletoolbench": STABLETOOLBENCH_TEST_FILES},
    "growth": {"stabletoolbench": STABLETOOLBENCH_TEST_FILES},
    "reworded": {"metatool": METATOOL_REWORDED_FILES, "stabletoolbench": STABLETOOLBENCH_TEST_FILES},
    "rotated": {"metatool": METATOOL_REWORDED_FILES, "stabletoolbench": STABLETOOLBENCH_TEST_FILES},
    "copied": COPIED_TEST_FILES,
    "copied_spaced": COPIED_TEST_FILES,
    "absent": {"metatool": ("similar_tools",), "mmlu": (MMLU_STANDALONE_FILE,), "hotpotqa": (HOTPOTQA_TEN_FILE,)},
    # "replaced" sends the list of the example, and the list with "None" in the place of the correct option and of
    # one other option, in the order of the example.
    "replaced": {"mmlu_na": (MMLU_TEST_FILE,)},
    "absent_random": {
        "metatool": ("similar_tools",),
        "mmlu": (MMLU_STANDALONE_FILE,),
        "hotpotqa": (HOTPOTQA_TEN_FILE,),
    },
    "unrelated": {
        "metatool": METATOOL_REWORDED_FILES,
        "mmlu": (MMLU_STANDALONE_FILE,),
        "hotpotqa": (HOTPOTQA_TEN_FILE,),
    },
    "own": {
        "mmlu": (MMLU_STANDALONE_FILE,),
        "hotpotqa": (HOTPOTQA_TEST_FILE,),
        "ecthr": (ECTHR_TEST_FILE,),
        "chaosnli": tuple(CHAOSNLI_NLI_FILES),
        "chaosnli_alpha": (CHAOSNLI_ALPHA_FILE,),
    },
    # "distractors" lists options of the example that are not correct, with no correct option and no "None".
    "distractors": {"metatool": ("similar_tools",), "mmlu": (MMLU_STANDALONE_FILE,)},
    # "removal" sends the list of the example, the list without each correct option, and the list without all of them.
    "removal": {
        "metatool": ("multi_tool",),
        "hotpotqa": (HOTPOTQA_TEST_FILE,),
        "ecthr": (ECTHR_VIOLATED_FILE,),
        "tickets": TICKETS_TEST_FILES,
    },
    # "mixed" sends the list of the example with its two correct options at the places of MIXED_PLACES.
    "mixed": {"metatool": ("multi_tool",)},
    # "with_none" sends the list of the example with the "None" candidate added.
    "with_none": {"ecthr": (ECTHR_TEST_FILE,)},
    # "yes_no" asks one yes/no question about each option of the example, and no list.
    "yes_no": {"metatool": ("multi_tool",), "hotpotqa": (HOTPOTQA_TEST_FILE,), "ecthr": (ECTHR_TEST_FILE,)},
}
# Dataset -> test files whose benchmark lets the model answer that no tool applies. Their lists end with this candidate.
NONE_TEST_FILES: dict[str, tuple[str, ...]] = {
    "metatool": ("similar_tools", "scenario", "reliability"),
    "stabletoolbench": (),
    "mmlu": (),
    "mmlu_na": (),
    "hotpotqa": (),
    "ecthr": (),
    "tickets": (),
    "chaosnli": (),
    "chaosnli_alpha": (),
}
NONE_NAME = "None"
NONE_DESCRIPTION = "No tool in the list is applicable to the user's query."
# Dataset -> the name and the description of its "None" candidate, where the options are not tools.
NONE_CANDIDATES = {
    "mmlu": (MMLU_NONE_NAME, ""),
    "mmlu_na": (MMLU_NONE_NAME, ""),
    "hotpotqa": ("None of the passages", "No passage in the list supports the answer to the question."),
    "ecthr": ("None of these articles", "The Court found no violation of an article in the list."),
}
# Dataset -> the instruction of every list of the dataset, where the options are not tools. The labels of HotpotQA
# mark the passages that support the answer, and those of ECtHR the articles that the Court found violated.
DATASET_INSTRUCTIONS = {
    "mmlu": "Choose the correct answer to the question.",
    "mmlu_na": "Choose the correct answer to the question.",
    "hotpotqa": "Choose every passage in the list that supports the answer to the question.",
    "ecthr": "Choose every article in the list that the European Court of Human Rights found violated in this case.",
    # The question of the NLI annotation in the words of the MNLI prompt (Williams et al., 2018, Figure 1), and the
    # alphaNLI task in the words of Bhagavatula et al. (2020), who asked people to "choose the more plausible
    # hypothesis".
    "chaosnli": "Choose how the hypothesis relates to the situation or event in the premise.",
    "chaosnli_alpha": "Choose the more plausible hypothesis of what happened between the two observations.",
    # The instruction of the team question of TypeSafe's example, unchanged.
    "tickets": "Which team should handle this?",
}
# Dataset -> other wordings of its instruction by name. A "removal" run sends the list of the example with each.
REMOVAL_WORDINGS = {
    "hotpotqa": {
        "may": "Choose every passage in the list that may support the answer to the question.",
        "definitely": "Choose every passage in the list that definitely supports the answer to the question.",
    },
}
# The instruction of the lists of a "removal" run on a dataset of tools. It does not say how many tools are correct.
REMOVAL_TOOL_INSTRUCTIONS = "Choose every tool in the list that is needed to solve the user's query."
# Dataset -> the yes/no question about one option, which is followed by the option.
YES_NO_QUESTIONS = {
    "metatool": "Is this tool needed to solve the user's query? Tool:",
    "hotpotqa": "Does this passage support the answer to the question? Passage:",
    "ecthr": "Did the European Court of Human Rights find a violation of this article in this case? Article:",
}
YES_NO_EXPERIMENT = "yes_no"
# The names of the lists of a "removal" run: the list of the example, the list without correct option number n, and
# the list without every correct option.
FULL_LIST = "full"
WITHOUT_LIST = "without"
WITHOUT_ALL_LIST = "without_all"
# The name of a list of the "mixed" experiment, followed by its number in MIXED_PLACES.
MIXED_LIST = "mixed"
# The places of the two correct options in each list of the "mixed" experiment, counted from 1. The first five put
# them next to each other at five places, and the last five put them 5 apart at five places. Together they vary the
# place of the pair as rotation does (Zheng et al., 2024) and its separation as Baker et al. (2024) do. Place 7 and 8
# is the released order of the MetaTool multi_tool lists, whose two correct tools are always there.
MIXED_PLACES = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (1, 6), (2, 7), (3, 8), (4, 9), (5, 10))
# The number of correct options that a list of the "mixed" experiment places.
MIXED_CORRECT = 2
# Dataset -> test files whose queries can have several correct tools. Jev's answer to a query with k correct tools is
# its k highest-probability tools.
SEVERAL_TOOL_TEST_FILES: dict[str, tuple[str, ...]] = {
    "metatool": ("multi_tool",),
    "stabletoolbench": STABLETOOLBENCH_TEST_FILES,
    "mmlu": (),
    "mmlu_na": (),
    "hotpotqa": HOTPOTQA_TEST_FILES,
    "ecthr": ECTHR_TEST_FILES,
    "tickets": TICKETS_TEST_FILES,
    "chaosnli": (),
    "chaosnli_alpha": (),
}
ONE_TOOL_INSTRUCTIONS = (
    "Choose the tool that is applicable to the user's query. If no tool in the list is applicable, choose None."
)
# The wordings of the instruction for two tools that are compared, by name, and the one a run uses by default.
TWO_TOOL_INSTRUCTIONS = {
    "one": "Two tools in the list are appropriate to solve the user's query. Choose one of them.",
    "both": "Two tools in the list are appropriate to solve the user's query. Choose both.",
}
TWO_TOOL_WORDING = "one"
# The "wording" experiment. Name of a wording -> an instruction that states the number of correct tools, written as a
# word in place of {number}. These wordings are sent for a query with two or more correct tools.
COUNTED_OPENING = "{number} tools in the list are appropriate to solve the user's query."
COUNTED_WORDINGS = {
    "one": f"{COUNTED_OPENING} Choose one of them.",
    "all": f"{COUNTED_OPENING} Choose all of them.",
    "equal": f"{COUNTED_OPENING} Choose all of them with equal probability.",
}
# Name of a wording -> an instruction that does not state the number of correct tools. It is sent for every query.
UNCOUNTED_WORDINGS = {"every": "Choose every tool in the list that is needed to solve the user's query."}
NUMBER_WORDS = {2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six"}
# In the "wording" experiment a list with fewer tools than this gets random other tools of the dataset added.
PADDED_LIST_TOOLS = 5
# The "growth" experiment. Dataset -> the list lengths that the padded list of an example is grown to with random
# other tools of the dataset.
GROWTH_LENGTHS = {"stabletoolbench": (20, 50, 100, 199)}
# The wordings that the "growth" experiment sends with every list.
GROWTH_WORDINGS = ("all", "every")
# The name of the padded list of an example before it is grown.
OWN_LIST = "own"
# The other lists of a "replaced" run, after Tam et al. (2025): "None" in the place of the correct option, and "None"
# in the place of one option that is not correct, chosen with the seed.
NONE_AS_ANSWER_LIST = "none_as_answer"
NONE_AS_DISTRACTOR_LIST = "none_as_distractor"
# The "reworded" experiment. One correct tool of a query is chosen with the seed, and the list that is sent holds only
# rewordings of its name and description, in a seeded order. Dataset -> the file of rewordings: the name of a tool ->
# its 5 rewordings. Claude Opus 5.5 wrote them on 2026-10-06 and 2026-10-07. A rewording of a StableToolBench API
# keeps the category and the tool of the name, and rewords the API name and the description. A blank description stays
# blank. A rewording of a MetaTool tool rewords the name and the description.
REWORDINGS_FILES = {
    "metatool": Path(__file__).parent / "rewordings" / "metatool.json",
    "stabletoolbench": Path(__file__).parent / "rewordings" / "stabletoolbench.json",
}
# The experiments whose lists hold only rewordings or copies of one tool. Every entry is correct, and "None" is not
# offered.
REWORDING_EXPERIMENTS = ("reworded", "rotated", "copied", "copied_spaced")
# The "copied" experiment lists one correct tool this many times. The copies are named by random IDs of this many of
# these characters, and each description holds the tool's name and description.
COPIED_TOOLS = 5
COPY_ID_LENGTH = 4
COPY_ID_CHARACTERS = "abcdefghijklmnopqrstuvwxyz0123456789"
# The "absent" experiments list this many tools that are not correct, and "None" with them. An MMLU question has 3
# choices that are not correct, and its "absent" list holds the 3.
ABSENT_LIST_TOOLS = 4
# The experiments whose lists do not get "None" added at the end: the lists of rewordings and of copies, and the
# "absent" lists, which hold "None" at a place of its own, and the "unrelated" lists, which offer no "None".
NO_ADDED_NONE_EXPERIMENTS = (
    *REWORDING_EXPERIMENTS,
    "absent",
    "absent_random",
    "unrelated",
    "distractors",
    "removal",
    "with_none",
)
# The "unrelated" experiment lists this many random tools, as many as the "copied" experiment lists copies.
UNRELATED_TOOLS = 5
REWORDED_INSTRUCTIONS = "Pick all the tools in the list that are relevant to the task at hand."
# The name of the list that holds the rewordings.
REWORDED_LIST = "reworded"
# The "rotated" experiment names a list by this and the number of places its rewordings are moved towards the start.
ROTATED_LIST = "rotated"
# Dataset -> the list lengths of the "length" experiment. MetaTool has 199 tools, so its last list holds every tool.
LIST_LENGTHS = {"metatool": (5, 10, 20, 50, 100, 199)}
# The name of the order in which a test file lists the tools.
RELEASED_ORDER = "released"
# Name of a placement -> how far down the list the correct tool goes: the share of the positions after the first.
PLACEMENTS = {
    "first": Fraction(0),
    "quarter": Fraction(1, 4),
    "middle": Fraction(1, 2),
    "three_quarters": Fraction(3, 4),
    "last": Fraction(1),
}
# The pairs of placements used for two correct tools with distractors between them.
SEPARATED_PLACEMENTS = (("first", "last"), ("first", "middle"), ("middle", "last"))
# The placement rule is decided for lists of at least this many tools, with at most this many correct tools.
PLACEMENT_MIN_TOOLS = 5
PLACEMENT_MAX_CORRECT = 2
# Seed of the order of the distractors, and of which of two correct tools comes first.
ORDER_SEED = 2026

# A bootstrap interval resamples the examples this many times from this seed, and leaves this share of the resampled
# means outside at each end, which gives a 95% interval.
BOOTSTRAP_RESAMPLES = 2000
BOOTSTRAP_SEED = 1
INTERVAL_TAIL = Fraction(1, 40)
# An answer counts as confident in the figures of a run when its highest probability is at least this. It is the
# value at which arXiv 2609.26550 counts. Rushab has not decided the threshold.
CONFIDENT_PROBABILITY = 0.9
# The figures of the probability distribution round a probability to this many decimals first. Jev returns values
# such as 0.33999999999999997 for 0.34, which would hide a tie.
PROBABILITY_DECIMALS = 6
# The expected calibration error puts the answers in this many bins of equal width by confidence.
ECE_BINS = 10
# A yes/no answer counts as yes when its probability of yes is at least this.
YES_PROBABILITY = 0.5
# The edges of the bins of the probability of yes, for the calibration of the yes/no answers to examples with two or
# more labels. A bin holds the probabilities above its lower edge up to its upper edge, and the first bin also holds 0.
# Rushab, 2026-10-15: 10 bins of width 0.1, as for ECE, in place of 5 bins that each held 50 or more answers.
YES_BIN_EDGES = tuple(step / 10 for step in range(11))
# The yes/no ECE is also given without this many bins from 0. Rushab, 2026-10-18: the bin from 0.0 to 0.1 holds 46% to
# 78% of the yes/no answers, most of them about distractors, and it sets the size of the ECE over every bin.
YES_ECE_SKIPPED_BINS = 1
# A table of runs lists the positions of a list that has fewer options than this. Rushab, 2026-10-08: "only if choice
# set is less than 10".
POSITIONS_SHOWN_BELOW = 10
# The runs of `docs/paper_plan.md`, each as the arguments of scripts/run/run_experiment.py: the experiment, the dataset,
# and the test files or the sample where the run does not send every example of the experiment. MMLU is run on
# 1,000 questions, and so are the HotpotQA runs with 5 cyclic permutations and the HotpotQA run with "None". The
# HotpotQA yes/no control is run on the 1,000 questions of the copied run, and the MetaTool one on the 497 multi-tool
# queries.
PAPER_RUNS: tuple[tuple[str, ...], ...] = (
    ("copied", "metatool"),
    ("copied_spaced", "mmlu", "--examples", "1000"),
    ("copied", "hotpotqa", "--examples", "1000"),
    ("copied", "ecthr"),
    ("rotated", "metatool"),
    ("position", "metatool", "--test-files", "similar_tools", "scenario", "reliability"),
    ("own", "mmlu", "--examples", "1000"),
    ("position", "metatool", "--test-files", "multi_tool"),
    ("position", "metatool", "--test-files", "multi_tool", "--two-tool-wording", "both"),
    ("removal", "metatool"),
    ("removal", "hotpotqa"),
    ("removal", "ecthr"),
    ("own", "ecthr"),
    ("unrelated", "metatool"),
    ("unrelated", "mmlu", "--examples", "1000"),
    ("unrelated", "hotpotqa", "--examples", "1000"),
    ("distractors", "metatool"),
    ("distractors", "mmlu", "--examples", "1000"),
    ("absent_random", "metatool"),
    ("absent_random", "mmlu", "--examples", "1000"),
    ("absent_random", "hotpotqa", "--examples", "1000"),
    ("absent", "mmlu", "--examples", "1000"),
    ("absent", "hotpotqa", "--examples", "1000"),
    ("with_none", "ecthr"),
    ("yes_no", "metatool"),
    ("yes_no", "hotpotqa", "--test-files", HOTPOTQA_TEN_FILE, "--examples", "1000"),
    ("yes_no", "ecthr"),
    ("removal", "tickets"),
)
# The definitions of the tables of runs: the title, the text and the rows of each table.
TABLES_DIR = REPO_ROOT / "scripts" / "definitions"
# The LaTeX tables of the paper, written by scripts/paper/paper_tables.py.
PAPER_TABLES_DIR = REPO_ROOT / "paper" / "tables"
# The figures of the paper, written by scripts/report/threshold_charts.py and scripts/report/reliability_chart.py.
PAPER_FIGURES_DIR = REPO_ROOT / "paper" / "figures"
# The runs of the lists with several correct options in paper_runs.json, by dataset: the label of the row, and the
# list of the run with the options in the released order. scripts/report/below_uniform.py reads them.
UNIFORM_DEFINITION = "paper_runs"
# The ChaosNLI runs compared with the shares of the 100 annotators of each example, by dataset and model, as results
# folders under RESULTS_DIR. Each sends the labels of every example in every cyclic order.
ANNOTATOR_RUNS = {
    "chaosnli": {
        JEV_MODEL: "chaosnli_own/2026-10-21_01",
        D1_MODEL: "chaosnli_own_d1/2026-10-21_01",
        LUNA_MODEL: "chaosnli_own_gpt-6-luna-decisions/2026-10-21_01",
    },
    "chaosnli_alpha": {
        JEV_MODEL: "chaosnli_alpha_own/2026-10-21_01",
        D1_MODEL: "chaosnli_alpha_own_d1/2026-10-21_01",
        LUNA_MODEL: "chaosnli_alpha_own_gpt-6-luna-decisions/2026-10-21_01",
    },
}
# The edges of the ten equal-width bins of the ChaosNLI charts.
ANNOTATOR_BIN_EDGES = tuple(step / 10 for step in range(11))
# A probability of 0 gives an infinite Kullback-Leibler divergence, so it is read as this value instead. The evaluation
# code of Nie et al. (2020) uses the same value.
ANNOTATOR_SMALLEST_PROBABILITY = 1e-15
# The figures of Table 5 of Nie et al. (2020) on the same examples, by test file: the Jensen-Shannon distance and the
# accuracy on the original label and on the label with the most votes, for the chance baseline and for RoBERTa-large.
ANNOTATOR_BASELINES = {
    "snli": {"Chance": (0.3830, 0.4472, 0.5370), "RoBERTa-large": (0.2210, 0.7490, 0.7867)},
    "mnli_m": {"Chance": (0.3023, 0.4509, 0.4634), "RoBERTa-large": (0.3112, 0.6742, 0.6354)},
    "alphanli": {"Chance": (0.3205, 0.5098, 0.5052), "RoBERTa-large": (0.2128, 0.8531, 0.8368)},
}
# The title of each ChaosNLI test file in a chart.
ANNOTATOR_TITLES = {"snli": "SNLI", "mnli_m": "MNLI", "alphanli": r"$\alpha$NLI"}
# The size of the ChaosNLI charts: the width, and the height of each row.
ANNOTATOR_PAGE_SIZE = (13.0, (4.0, 2.4))
ANNOTATOR_PAPER_SIZE = (6.3, (2.0, 1.2))
# The size of the ChaosNLI gap chart, which has one row: the width and the height of the row.
ANNOTATOR_GAP_PAGE_SIZE = (13.0, 4.0)
ANNOTATOR_GAP_PAPER_SIZE = (6.3, 1.75)
# The run of each dataset whose lists the allocation table of the paper counts, by the label of its row in
# paper_runs.json, with the names of the lists it counts. MetaTool counts the 10 placements of the "mixed"
# experiment, so its cells are means over them. HotpotQA and ECtHR count every rotation of the "own" experiment,
# named by None, because a list of n choices has n rotations and 60 HotpotQA lists have fewer than 10 passages.
ALLOCATION_RUNS: dict[str, tuple[str, tuple[str, ...] | None]] = {
    "MetaTool": (
        "MetaTool: two correct tools, 10 placements of the pair",
        tuple(f"{MIXED_LIST}_{number}" for number in range(len(MIXED_PLACES))),
    ),
    "HotpotQA": ('HotpotQA: the passages of the question in every cyclic permutation, "supports"', None),
    "ECtHR": ("ECtHR: cases with 2 to 4 violated articles", None),
}
# The threshold analysis and the counts below 1/n read the same lists as the allocation table.
UNIFORM_RUNS = ALLOCATION_RUNS
# The datasets whose rows are also counted by the number of labels of the example.
UNIFORM_BY_LABELS = ("ECtHR",)
# The yes/no run of each dataset of UNIFORM_RUNS in paper_runs.json, by the label of its row. scripts/report/
# threshold_charts.py compares the list of UNIFORM_RUNS with these yes/no questions on the same examples.
THRESHOLD_YES_NO_RUNS = {
    "MetaTool": "MetaTool: a yes/no question per tool",
    "HotpotQA": "HotpotQA: a yes/no question per passage",
    "ECtHR": "ECtHR: a yes/no question per article",
}
# The run of each dataset of UNIFORM_RUNS in paper_runs.json with five identical copies of one correct choice, by the
# label of its row.
COPIES_RUNS = {
    "MetaTool": "MetaTool: 5 duplicates of one correct tool",
    "HotpotQA": "HotpotQA: 5 duplicates of one supporting passage",
    "ECtHR": "ECtHR: 5 duplicates of one violated article",
}
# The table of the appendix made by scripts/paper/paper_intervals.py: the 95% bootstrap intervals of the main figures
# of the paper, as a LaTeX file in PAPER_TABLES_DIR.
INTERVALS_PAPER_TABLE = "intervals"
# The three models of the paper, in the order of its tables.
EXAMPLE_TABLE_MODELS = (JEV_MODEL, D1_MODEL, LUNA_MODEL)
# The short name of each model in the header of that table, which is too narrow for the full names.
EXAMPLE_MODEL_HEADERS = {JEV_MODEL: "Jev", D1_MODEL: "d1", LUNA_MODEL: "Luna"}
# One example from each dataset and test file, for the table of the appendix: the dataset, the test file, the results
# folder of Jev and the list in it. The folders of the other models add the model's name from RESULTS_MODEL_NAMES.
EXAMPLE_TABLE_ROWS = (
    ("metatool", "similar_tools", "metatool_position/2026-10-11_01", "released"),
    ("metatool", "scenario", "metatool_position/2026-10-11_01", "released"),
    ("metatool", "multi_tool", "metatool_removal/2026-10-11_01", "full"),
    ("hotpotqa", "validation", "hotpotqa_removal/2026-10-11_01", "full"),
    ("ecthr", "test", "ecthr_own/2026-10-11_01", "rotated_0"),
    ("chaosnli", "snli", "chaosnli_own/2026-10-21_01", "rotated_0"),
    ("chaosnli", "mnli_m", "chaosnli_own/2026-10-21_01", "rotated_0"),
    ("chaosnli_alpha", "alphanli", "chaosnli_alpha_own/2026-10-21_01", "rotated_0"),
)
# The name of each test file in that table.
EXAMPLE_TITLES = {
    "similar_tools": "MetaTool, one correct tool among tools with similar descriptions",
    "scenario": "MetaTool, one correct tool among the tools of a scenario",
    "multi_tool": "MetaTool, two correct tools",
    "validation": "HotpotQA, two passages support the answer",
    "test": "ECtHR, the articles a case violates",
    "snli": "ChaosNLI SNLI, the votes of 100 annotators",
    "mnli_m": "ChaosNLI MNLI, the votes of 100 annotators",
    "alphanli": "ChaosNLI $\\alpha$NLI, the votes of 100 annotators",
}
# A query or a choice longer than this many characters is cut at a space and followed by an ellipsis.
EXAMPLE_QUERY_CHARACTERS = 420
EXAMPLE_CHOICE_CHARACTERS = 170
# The table of those examples, as a LaTeX file in PAPER_TABLES_DIR.
EXAMPLES_PAPER_TABLE = "examples"
# The ChaosNLI table and figure of the paper, written by scripts/paper/paper_annotators.py.
ANNOTATORS_PAPER_TABLE = "chaosnli"
ANNOTATORS_PAPER_FIGURE = "annotator_gap"
# The ECE of the probabilities against the annotators' shares, a LaTeX file in PAPER_TABLES_DIR.
ANNOTATORS_ECE_PAPER_TABLE = "chaosnli_calibration"
# The thresholds of the charts, from 0 to 1 in steps of 0.01, and those of the table under them.
THRESHOLD_STEPS = 100
THRESHOLDS_TABLED = (0.1, 0.25, 0.5)
# The width of a threshold chart and the height of each of its rows, in inches: on a page of docs/, and across the two
# columns of the paper.
THRESHOLD_PAGE_SIZE = (13.0, 3.6)
THRESHOLD_PAPER_SIZE = (6.3, 1.9)
# The ticks of both axes of every threshold chart, the major ones labelled and the minor ones not.
THRESHOLD_MAJOR_TICKS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
THRESHOLD_MINOR_TICKS = (0.1, 0.3, 0.5, 0.7, 0.9)
# The figures of the paper made by scripts/report/threshold_charts.py --paper, each a PDF file in PAPER_FIGURES_DIR
# with the measures of src/grjev/thresholds.py that it draws: exact set accuracy.
THRESHOLD_PAPER_FIGURES = {
    "exact_set": ("Exact set accuracy",),
}
# The table of the paper made by scripts/report/threshold_charts.py --paper: the best exact set accuracy over the
# thresholds, list against yes/no, as a LaTeX file in PAPER_TABLES_DIR.
THRESHOLD_PAPER_TABLE = "thresholds"
# The table of the appendix made by the same script: for each model, dataset and form, the threshold with the highest
# exact set accuracy, the measures at that threshold and the best F1.
THRESHOLD_PAPER_DETAIL_TABLE = "threshold_detail"
# The width of the reliability diagram of the yes/no answers and the heights of its two rows, the diagram and its
# distance from the diagonal, in inches: on a page of docs/, and across the two columns of the paper.
RELIABILITY_PAGE_SIZE = (13.0, (4.0, 2.4))
RELIABILITY_PAPER_SIZE = (6.3, (1.75, 1.1))
# The gaps of the constrained layout of a figure of the paper: the padding around each panel and the space between
# panels, as fractions of the figure.
PAPER_FIGURE_PADS = {"w_pad": 0.01, "h_pad": 0.01, "wspace": 0.03, "hspace": 0.02}
# The resolution of every figure, in dots per inch: the pixels of a PNG and of any raster part of a PDF. Rushab asked
# for 600 dpi on 2026-10-19.
FIGURE_DPI = 600

# The tool list of a processed dataset. Every other .jsonl file in the folder is a test file.
TOOLS_FILE_NAME = "tools.jsonl"
WORD_PATTERN = r"[a-z][a-z'-]*"
# English stop words, separated by spaces.
STOP_WORDS_TEXT = """
a about above after again against all am an and any are aren't as at be because been before being below between both
but by can can't cannot could couldn't did didn't do does doesn't doing don't down during each few for from further
had hadn't has hasn't have haven't having he he'd he'll he's her here here's hers herself him himself his how how's i
i'd i'll i'm i've if in into is isn't it it's its itself let's me more most mustn't my myself no nor not of off on
once only or other ought our ours ourselves out over own same shan't she she'd she'll she's should shouldn't so some
such than that that's the their theirs them themselves then there there's these they they'd they'll they're they've
this those through to too under until up very was wasn't we we'd we'll we're we've were weren't what what's when
when's where where's which while who who's whom why why's with won't would wouldn't you you'd you'll you're you've
your yours yourself yourselves
"""

# The number of tools named at each end of a count over the tools.
EXTREMES_SHOWN = 5
# A histogram has at most this many bins.
HISTOGRAM_BINS = 40
# A histogram gets logarithmic bins when its largest value is this many times its median.
LOG_BINS_RATIO = 8
# The dashboard loads one file of statistics per dataset from this folder.
DASHBOARD_STATS_DIR = REPO_ROOT / "docs" / "stats"

# Dataset name -> the arguments of grjev.download.download_files: base URL, SHA-256 by path, destination folder.
DOWNLOADS = {
    "metatool": (METATOOL_BASE_URL, METATOOL_SHA256, METATOOL_RAW_DIR),
    "stabletoolbench": (STABLETOOLBENCH_BASE_URL, STABLETOOLBENCH_SHA256, STABLETOOLBENCH_RAW_DIR),
    "bfcl": (BFCL_BASE_URL, BFCL_SHA256, BFCL_RAW_DIR),
    "mmlu": (MMLU_BASE_URL, MMLU_SHA256, MMLU_RAW_DIR),
    "mmlu_na": (MMLU_BASE_URL, MMLU_SHA256, MMLU_RAW_DIR),
    "hotpotqa": (HOTPOTQA_BASE_URL, HOTPOTQA_SHA256, HOTPOTQA_RAW_DIR),
    "ecthr": (ECTHR_BASE_URL, ECTHR_SHA256, ECTHR_RAW_DIR),
    "chaosnli": (CHAOSNLI_BASE_URL, CHAOSNLI_SHA256, CHAOSNLI_RAW_DIR),
    "chaosnli_alpha": (CHAOSNLI_BASE_URL, CHAOSNLI_SHA256, CHAOSNLI_RAW_DIR),
}

# Dataset name -> where its files in the common format are written.
PROCESSED_DIRS = {
    "metatool": METATOOL_PROCESSED_DIR,
    "stabletoolbench": STABLETOOLBENCH_PROCESSED_DIR,
    "bfcl": BFCL_PROCESSED_DIR,
    "mmlu": MMLU_PROCESSED_DIR,
    "mmlu_na": MMLU_NA_PROCESSED_DIR,
    "hotpotqa": HOTPOTQA_PROCESSED_DIR,
    "ecthr": ECTHR_PROCESSED_DIR,
    "tickets": TICKETS_PROCESSED_DIR,
    "chaosnli": CHAOSNLI_PROCESSED_DIR,
    "chaosnli_alpha": CHAOSNLI_ALPHA_PROCESSED_DIR,
}
# Dataset name -> its test files, in the order they are shown.
TEST_FILES = {
    "metatool": tuple(METATOOL_TEST_FILES),
    "stabletoolbench": STABLETOOLBENCH_TEST_FILES,
    "bfcl": BFCL_TEST_FILES,
    "mmlu": MMLU_TEST_FILES,
    "mmlu_na": (MMLU_TEST_FILE,),
    "hotpotqa": HOTPOTQA_TEST_FILES,
    "ecthr": ECTHR_TEST_FILES,
    "tickets": TICKETS_TEST_FILES,
    "chaosnli": tuple(CHAOSNLI_NLI_FILES),
    "chaosnli_alpha": (CHAOSNLI_ALPHA_FILE,),
}
