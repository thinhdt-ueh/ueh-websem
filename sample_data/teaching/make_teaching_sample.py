"""Teaching model and simulated data: continuance of an AI-assisted SEM tool
(the Phase 2 research model of the JABES paper).

Writes, next to this script:
  AI-SEM_teaching_model.json             main model (13 constructs, 14 paths)
  AI-SEM_teaching_model_moderation.json  + statistical background and EE x SB -> CI
  AI-SEM_teaching_data.xlsx              Data, Codebook, Model, True_parameters, Teaching_notes
Run with the AI-SEM virtual environment (numpy, pandas, openpyxl).
"""
import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 20261123
N = 400
rng = np.random.default_rng(SEED)

# ------------------------------------------------------------------ constructs and items
# id, English name, Vietnamese name, items: (code, EN wording, VI wording, loading)
C = [
    ("sq", "System quality", "Chất lượng hệ thống", [
        ("SQ1", "AI-SEM operates reliably.", "AI-SEM hoạt động ổn định.", .84),
        ("SQ2", "AI-SEM returns results quickly.", "AI-SEM trả kết quả nhanh.", .80),
        ("SQ3", "AI-SEM is easy to navigate.", "Giao diện AI-SEM dễ thao tác.", .83),
        ("SQ4", "AI-SEM works on the devices I use.", "AI-SEM chạy tốt trên thiết bị tôi dùng.", .74)]),
    ("oq", "Output quality", "Chất lượng kết quả", [
        ("OQ1", "AI-SEM's estimates are accurate.", "Kết quả ước lượng của AI-SEM chính xác.", .86),
        ("OQ2", "Its reports are complete for publication.", "Báo cáo của AI-SEM đủ để đưa vào bài báo.", .81),
        ("OQ3", "Its explanations help me interpret results.", "Phần giải thích giúp tôi diễn giải kết quả.", .83),
        ("OQ4", "Its results agree with other SEM software I have used.", "Kết quả khớp với phần mềm SEM khác tôi từng dùng.", .78)]),
    ("pe", "Performance expectancy", "Kỳ vọng hiệu quả", [
        ("PE1", "AI-SEM is useful for my research.", "AI-SEM hữu ích cho nghiên cứu của tôi.", .87),
        ("PE2", "It helps me complete analyses more quickly.", "AI-SEM giúp tôi phân tích nhanh hơn.", .85),
        ("PE3", "It improves the quality of my analyses.", "AI-SEM nâng cao chất lượng phân tích của tôi.", .82)]),
    ("ee", "Effort expectancy", "Kỳ vọng nỗ lực", [
        ("EE1", "Learning AI-SEM is easy for me.", "Tôi học cách dùng AI-SEM dễ dàng.", .85),
        ("EE2", "Specifying a model in AI-SEM is clear.", "Việc vẽ mô hình trong AI-SEM rõ ràng.", .83),
        ("EE3", "It is easy to become skilful with AI-SEM.", "Tôi dễ dàng thành thạo AI-SEM.", .86)]),
    ("ttf", "Task–technology fit", "Sự phù hợp công việc – công nghệ", [
        ("TTF1", "AI-SEM's functions match my analysis tasks.", "Chức năng của AI-SEM phù hợp công việc phân tích của tôi.", .84),
        ("TTF2", "It covers the tests my studies require (e.g. mediation, moderation, power).", "AI-SEM có đủ các kiểm định nghiên cứu của tôi cần (trung gian, điều tiết, power).", .80),
        ("TTF3", "It fits the way I conduct quantitative research.", "AI-SEM phù hợp cách tôi làm nghiên cứu định lượng.", .83)]),
    ("tai", "Trust in AI", "Niềm tin vào AI", [
        ("TAI1", "AI-SEM's AI features are reliable.", "Các tính năng AI của AI-SEM đáng tin cậy.", .82),
        ("TAI2", "They have the functionality I need.", "Các tính năng AI có đủ chức năng tôi cần.", .80),
        ("TAI3", "They help me when I need them.", "Các tính năng AI hỗ trợ tôi khi cần.", .79),
        ("TAI4", "I can depend on AI-generated output after checking it.", "Tôi có thể dựa vào kết quả do AI tạo sau khi đã kiểm tra.", .50)]),
    ("pr", "Perceived risk", "Rủi ro cảm nhận", [
        ("PR1", "I worry that AI-SEM may produce wrong estimates.", "Tôi lo AI-SEM có thể cho kết quả sai.", .80),
        ("PR2", "Using AI-generated reports may breach academic integrity.", "Dùng báo cáo do AI viết có thể vi phạm liêm chính học thuật.", .78),
        ("PR3", "Synthetic data features could be misused.", "Tính năng sinh dữ liệu giả lập có thể bị lạm dụng.", .76),
        ("PR4", "Relying on an AI-built tool is risky for my publications.", "Phụ thuộc vào công cụ do AI xây dựng là rủi ro cho công bố của tôi.", .79)]),
    ("pv", "Price value", "Giá trị kinh tế", [
        ("PV1", "AI-SEM is good value.", "AI-SEM mang lại giá trị tốt.", .83),
        ("PV2", "Being free, it saves me or my institution licence costs.", "Vì miễn phí, AI-SEM giúp tôi/trường tiết kiệm chi phí bản quyền.", .85),
        ("PV3", "Its benefits outweigh the time I invest.", "Lợi ích của AI-SEM lớn hơn thời gian tôi bỏ ra.", .80)]),
    ("ci", "Continuance intention", "Ý định tiếp tục sử dụng", [
        ("CI1", "I intend to continue using AI-SEM.", "Tôi dự định tiếp tục dùng AI-SEM.", .88),
        ("CI2", "I will use AI-SEM rather than alternatives.", "Tôi sẽ dùng AI-SEM thay vì phần mềm khác.", .84),
        ("CI3", "I would recommend AI-SEM to colleagues.", "Tôi sẽ giới thiệu AI-SEM cho đồng nghiệp.", .86)]),
    ("use", "Use of AI-SEM", "Mức độ sử dụng", [
        ("USE1", "I use AI-SEM frequently.", "Tôi sử dụng AI-SEM thường xuyên.", .85),
        ("USE2", "I use many of AI-SEM's analysis types.", "Tôi dùng nhiều loại phân tích của AI-SEM.", .81),
        ("USE3", "I have analysed several projects with AI-SEM.", "Tôi đã phân tích nhiều dự án bằng AI-SEM.", .83)]),
    ("prc", "Perceived research capability", "Năng lực nghiên cứu cảm nhận", [
        ("PRC1", "I can design a quantitative study.", "Tôi có thể thiết kế một nghiên cứu định lượng.", .80),
        ("PRC2", "I can choose and estimate an appropriate SEM.", "Tôi có thể chọn và ước lượng mô hình SEM phù hợp.", .86),
        ("PRC3", "I can interpret and report SEM results to journal standards.", "Tôi có thể diễn giải và trình bày kết quả SEM theo chuẩn tạp chí.", .85),
        ("PRC4", "I can assess the required sample size.", "Tôi có thể xác định cỡ mẫu cần thiết.", .77)]),
    ("rp", "Research productivity", "Năng suất nghiên cứu", [
        ("RP1", "I have submitted more SEM-based manuscripts in the past year.", "Năm qua tôi gửi đăng nhiều bản thảo dùng SEM hơn.", .83),
        ("RP2", "More of my SEM-based manuscripts have been accepted.", "Nhiều bản thảo dùng SEM của tôi được chấp nhận hơn.", .80),
        ("RP3", "I move from data to a first draft faster.", "Tôi đi từ dữ liệu đến bản nháp đầu tiên nhanh hơn.", .78)]),
    ("sdt", "Sustainable digital transformation", "Chuyển đổi số bền vững", [
        ("SDT_E1", "AI-SEM reduces my institution's software spending.", "AI-SEM giúp trường giảm chi phí phần mềm.", .78),
        ("SDT_E2", "It reduces dependence on foreign vendors.", "AI-SEM giảm phụ thuộc vào nhà cung cấp nước ngoài.", .75),
        ("SDT_E3", "It saves staff time.", "AI-SEM tiết kiệm thời gian cho cán bộ.", .77),
        ("SDT_S1", "It gives researchers at less-funded institutions the same tools.", "AI-SEM giúp nhà nghiên cứu ở trường ít kinh phí có công cụ như trường lớn.", .79),
        ("SDT_S2", "It builds analytical skills in my institution.", "AI-SEM nâng cao kỹ năng phân tích trong trường tôi.", .80),
        ("SDT_S3", "It supports teaching in Vietnamese.", "AI-SEM hỗ trợ giảng dạy bằng tiếng Việt.", .74),
        ("SDT_N1", "It runs on existing computers without new hardware.", "AI-SEM chạy trên máy hiện có, không cần mua phần cứng mới.", .73),
        ("SDT_N2", "Online training reduces travel.", "Đào tạo trực tuyến giảm việc đi lại.", .72),
        ("SDT_N3", "Local, offline use reduces server resources.", "Chạy offline trên máy cá nhân giảm tài nguyên máy chủ.", .74)]),
]
SB = ("sb", "Statistical background", "Nền tảng thống kê", [
    ("SB1", "I have formal training in multivariate statistics.", "Tôi được đào tạo bài bản về thống kê đa biến.", .84),
    ("SB2", "I have used SEM software before AI-SEM.", "Tôi đã dùng phần mềm SEM trước khi dùng AI-SEM.", .82),
    ("SB3", "I can explain how PLS-SEM estimates a model.", "Tôi giải thích được cách PLS-SEM ước lượng mô hình.", .80)])

EXO = ["sq", "oq", "pe", "ee", "ttf", "tai", "pr", "pv", "sb"]
# designed (true) structural coefficients on standardized latent variables
B_CI = {"sq": .16, "oq": .16, "pe": None, "ee": .15, "ttf": .14, "tai": .08, "pr": -.13, "pv": .00}
B_PE_BY_ROLE = {"Lecturer": .12, "PhD student": .34, "Master's student": .22}
B_EE_X_SB = -.20
B_USE_CI = .55
B_PRC_USE = .45
B_RP = {"use": .20, "prc": .38}
B_SDT_USE_BY_INST = {"Public": .32, "Private": .08}
B_SDT_PRC = .30


def corr_exo():
    k = len(EXO)
    R = np.full((k, k), .35)
    i_pr, i_sb = EXO.index("pr"), EXO.index("sb")
    R[i_pr, :] = R[:, i_pr] = -.22
    R[i_sb, :] = R[:, i_sb] = .10
    R[i_pr, i_sb] = R[i_sb, i_pr] = -.05
    for a, b, r in [("sq", "ee", .50), ("oq", "tai", .45), ("pe", "ttf", .50), ("oq", "pe", .45)]:
        ia, ib = EXO.index(a), EXO.index(b)
        R[ia, ib] = R[ib, ia] = r
    np.fill_diagonal(R, 1)
    return R


def endogenous(systematic):
    """Add a normal error so the latent variable has variance about 1, then standardize."""
    v = systematic.var()
    e = rng.normal(0, np.sqrt(max(1 - v, .25)), len(systematic))
    x = systematic + e
    return (x - x.mean()) / x.std()


def likert(latent, loading, centre=4.7, spread=1.2):
    raw = loading * latent + rng.normal(0, np.sqrt(1 - loading ** 2), len(latent))
    return np.clip(np.round(centre + spread * raw), 1, 7).astype(int)


def generate(n):
    """One sample of n respondents from the population (uses the module-level rng)."""
    # respondents
    role = rng.choice(list(B_PE_BY_ROLE), n, p=[.35, .25, .40])
    unis = {f"U{i:02d}": ("Public" if i <= 7 else "Private") for i in range(1, 13)}
    uni = rng.choice(list(unis), n, p=np.r_[np.full(7, .6 / 7), np.full(5, .4 / 5)])
    inst = np.array([unis[u] for u in uni])

    L = pd.DataFrame(rng.multivariate_normal(np.zeros(len(EXO)), corr_exo(), n), columns=EXO)
    L = (L - L.mean()) / L.std()
    b_pe = np.array([B_PE_BY_ROLE[r] for r in role])
    sys_ci = sum(B_CI[k] * L[k] for k in B_CI if B_CI[k] is not None) + b_pe * L["pe"] + B_EE_X_SB * L["ee"] * L["sb"]
    L["ci"] = endogenous(sys_ci)
    L["use"] = endogenous(B_USE_CI * L["ci"])
    L["prc"] = endogenous(B_PRC_USE * L["use"])
    L["rp"] = endogenous(B_RP["use"] * L["use"] + B_RP["prc"] * L["prc"])
    b_sdt = np.array([B_SDT_USE_BY_INST[i] for i in inst])
    L["sdt"] = endogenous(b_sdt * L["use"] + B_SDT_PRC * L["prc"])

    data = pd.DataFrame({"ID": [f"R{i:03d}" for i in range(1, n + 1)]})
    data["Role"] = role
    data["University"] = uni
    data["Institution_type"] = inst
    data["Gender"] = rng.choice(["Female", "Male"], n, p=[.56, .44])
    age_rng = {"Lecturer": (30, 58), "PhD student": (26, 45), "Master's student": (22, 36)}
    data["Age"] = [int(rng.integers(*age_rng[r])) for r in role]
    data["Years_using_SEM"] = np.clip(np.round(rng.gamma(2, 1.2, n) + (role == "Lecturer") * 2), 0, 15).astype(int)
    centres = {"pr": 3.5, "pv": 5.4, "sb": 4.0}
    dl = None
    for cid, _, _, items in C + [SB]:
        lat = L[cid] if cid != "sdt" else None
        for code, _, _, lam in items:
            if cid == "sdt":  # three dimensions under one construct: economic, social, environmental
                dim = {"E": 0, "S": 1, "N": 2}[code[4]]
                if dl is None:
                    dl = [.88 * L["sdt"] + rng.normal(0, np.sqrt(1 - .88 ** 2), n) for _ in range(3)]
                data[code] = likert(dl[dim], lam / .88 if lam / .88 < .97 else .96)
            else:
                data[code] = likert(lat, lam, centre=centres.get(cid, 4.7))
    data["SB_level"] = np.where(data[["SB1", "SB2", "SB3"]].mean(axis=1) >= 4.5, "High", "Low")
    return data


def main():
    data = generate(N)

    # ------------------------------------------------------------------ model JSON
    pos = {"sq": (80, 40), "oq": (80, 140), "pe": (80, 240), "ee": (80, 340), "ttf": (80, 440), "tai": (80, 540),
           "pr": (80, 640), "pv": (80, 740), "ci": (420, 390), "use": (660, 390), "prc": (900, 160),
           "rp": (1140, 390), "sdt": (900, 640), "sb": (420, 640), "ee_x_sb": (420, 160)}

    def construct(cid, name, items):
        return {"id": cid, "name": name, "mode": "A", "indicators": [i[0] for i in items],
                "x": pos[cid][0], "y": pos[cid][1]}

    paths = [{"source": k, "target": "ci"} for k in B_CI] + [
        {"source": "ci", "target": "use"}, {"source": "use", "target": "prc"}, {"source": "use", "target": "rp"},
        {"source": "use", "target": "sdt"}, {"source": "prc", "target": "rp"}, {"source": "prc", "target": "sdt"}]
    main_model = {"format": "pls-sem-web-model", "version": 1,
                  "constructs": [construct(c[0], c[1], c[3]) for c in C], "paths": paths}
    mod = json.loads(json.dumps(main_model))
    mod["constructs"].append(construct(SB[0], SB[1], SB[3]))
    mod["constructs"].append({"id": "ee_x_sb", "name": "Effort expectancy x Statistical background", "mode": "I",
                              "indicators": [], "interaction_of": ["ee", "sb"], "calc_method": "two_stage",
                              "product_term_generation": "standardized", "x": pos["ee_x_sb"][0], "y": pos["ee_x_sb"][1]})
    mod["paths"] += [{"source": "sb", "target": "ci"}, {"source": "ee_x_sb", "target": "ci"}]
    json.dump(main_model, open(os.path.join(HERE, "AI-SEM_teaching_model.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(mod, open(os.path.join(HERE, "AI-SEM_teaching_model_moderation.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # ------------------------------------------------------------------ workbook
    code_rows = [{"Construct_ID": cid.upper(), "Construct_EN": en, "Construct_VI": vi, "Item": code,
                  "Wording_EN": w_en, "Wording_VI": w_vi, "Scale": "1 = Strongly disagree ... 7 = Strongly agree"}
                 for cid, en, vi, items in C + [SB] for code, w_en, w_vi, _ in items]
    code_rows += [{"Construct_ID": "-", "Construct_EN": "Respondent profile", "Construct_VI": "Thông tin người trả lời",
                   "Item": k, "Wording_EN": v, "Wording_VI": vv, "Scale": s} for k, v, vv, s in [
        ("Role", "Lecturer, PhD student or Master's student", "Giảng viên, NCS hoặc học viên cao học", "Categorical"),
        ("University", "University code U01-U12", "Mã trường U01-U12", "Categorical"),
        ("Institution_type", "Public (U01-U07) or Private (U08-U12)", "Công lập (U01-U07) hoặc tư thục (U08-U12)", "Categorical"),
        ("Gender", "Female / Male", "Nữ / Nam", "Categorical"),
        ("Age", "Age in years", "Tuổi", "Number"),
        ("Years_using_SEM", "Years of using SEM", "Số năm sử dụng SEM", "Number"),
        ("SB_level", "High if mean(SB1-SB3) >= 4.5, else Low", "High nếu trung bình SB1-SB3 >= 4,5, ngược lại Low", "Categorical")]]
    names = {c[0]: c[1] for c in C + [SB]}
    model_rows = [{"Hypothesis": h, "Path": f"{names[s]} -> {names[t]}", "Expected sign": sg}
                  for h, s, t, sg in [("H1", "sq", "ci", "+"), ("H2", "oq", "ci", "+"), ("H3", "pe", "ci", "+"),
                                      ("H4", "ee", "ci", "+"), ("H5", "ttf", "ci", "+"), ("H6", "tai", "ci", "+"),
                                      ("H7", "pr", "ci", "-"), ("H8", "pv", "ci", "+"), ("H9", "ci", "use", "+"),
                                      ("H10", "use", "prc", "+"), ("H11", "use", "rp", "+"), ("H12", "use", "sdt", "+"),
                                      ("H13", "prc", "rp", "+"), ("H14", "prc", "sdt", "+")]]
    model_rows += [{"Hypothesis": "H15a", "Path": "Statistical background moderates Effort expectancy -> Continuance intention",
                    "Expected sign": "- (weakens)"},
                   {"Hypothesis": "H15c", "Path": "Performance expectancy -> Continuance intention differs by Role (MGA)",
                    "Expected sign": "stronger for PhD students"},
                   {"Hypothesis": "H15d", "Path": "Use -> Sustainable digital transformation differs by Institution_type (MGA)",
                    "Expected sign": "stronger for Public"}]
    true_rows = [{"Path": f"{names[k]} -> Continuance intention", "True coefficient": v} for k, v in B_CI.items() if v is not None]
    true_rows += [{"Path": "Performance expectancy -> Continuance intention",
                   "True coefficient": "Lecturer .12; PhD student .34; Master's student .22 (pooled about .22)"},
                  {"Path": "Effort expectancy x Statistical background -> Continuance intention", "True coefficient": B_EE_X_SB},
                  {"Path": "Continuance intention -> Use", "True coefficient": B_USE_CI},
                  {"Path": "Use -> Perceived research capability", "True coefficient": B_PRC_USE},
                  {"Path": "Use -> Research productivity", "True coefficient": B_RP["use"]},
                  {"Path": "Perceived research capability -> Research productivity", "True coefficient": B_RP["prc"]},
                  {"Path": "Use -> Sustainable digital transformation", "True coefficient": "Public .32; Private .08"},
                  {"Path": "Perceived research capability -> Sustainable digital transformation", "True coefficient": B_SDT_PRC},
                  {"Path": "Weak indicator by design", "True coefficient": "TAI4 loading .50 (candidate for deletion)"},
                  {"Path": "Generator", "True coefficient": f"numpy default_rng seed {SEED}, n = {N}; make_teaching_sample.py"}]
    with pd.ExcelWriter(os.path.join(HERE, "AI-SEM_teaching_data.xlsx"), engine="openpyxl") as xw:
        data.to_excel(xw, sheet_name="Data", index=False)
        pd.DataFrame(code_rows).to_excel(xw, sheet_name="Codebook", index=False)
        pd.DataFrame(model_rows).to_excel(xw, sheet_name="Model", index=False)
        pd.DataFrame(true_rows).to_excel(xw, sheet_name="True_parameters", index=False)
    data.to_csv(os.path.join(HERE, "AI-SEM_teaching_data.csv"), index=False, encoding="utf-8")
    print(data.shape, data["Role"].value_counts().to_dict(), data["Institution_type"].value_counts().to_dict())


if __name__ == "__main__":
    main()
