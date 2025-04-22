import configparser
import numpy as np

config = configparser.ConfigParser()
config.read('config.ini', encoding='utf-8')
JP_EDGES = 164
US_EDGES = 122


class QEC:
    enable = config['qec'].getboolean('enable')
    input_file = config['qec'].get('input_file')
    output_QEC_file = config['qec'].get('output_QEC_file')
    output_noisy_file = config['qec'].get('output_noisy_file')
    verbose = config['qec'].getboolean('verbose')
    show_err_plot = config['qec'].getboolean('show_err_plot')
    save_output = config['qec'].getboolean('save_output')


class Noise:
    attenuation_mu = config['noise'].getfloat('attenuation_mu')
    attenuation_L = config['noise'].getfloat('attenuation_L')


class Routing:
    enable_t1 = config['routing'].getboolean('enable_t1')
    enable_t2 = config['routing'].getboolean('enable_t2')
    enable_t3 = config['routing'].getboolean('enable_t3')
    enable_t4 = config['routing'].getboolean('enable_t4')
    enable_t5 = config['routing'].getboolean('enable_t5')
    enable_t6 = config['routing'].getboolean('enable_t6')
    enable_qfind = config['routing'].getboolean('enable_qfind')

    # TODO: add more uses to this config: use US/JP topology in the code
    # currently only changes the alpha/beta formula on multi-SD routing
    use_jp_topology = config['routing'].getboolean('use_jp_topology')

    # on T1 - 6
    class T1:
        graph_fidelity_file = config['routing.t1'].get('graph_fidelity_file')
        output_file = config['routing.t1'].get('output_file')
        topology_nodes_file = config['routing.t1'].get('topology_nodes_file')
        topology_edges_file = config['routing.t1'].get('topology_edges_file')

        count = config['routing.t1'].getint('t1_count')

        x_start = config['routing.t1'].getfloat('t1_x_start')
        x_end = config['routing.t1'].getfloat('t1_x_end')
        x_step = config['routing.t1'].getfloat('t1_x_step')
        x = np.arange(x_start, x_end, x_step)

        topology_fidelity_mode = config['routing.t1'].getint('t1_topology_fidelity_mode')
        nrof_requests = config['routing.t1'].getint('t1_nrof_requests')
        alg1_mode = config['routing.t1'].getint('t1_alg1_mode')
        link_capacity = config['routing.t1'].getint('t1_link_capacity')
        random_topology = config['routing.t1'].getint('t1_random_topology')
        random_topology_mode = config['routing.t1'].getint('t1_random_topology_mode')
        random_topology_nodes_num = config['routing.t1'].getint('t1_random_topology_nodes_num')

        enable_hspf = config['routing.t1'].getint('enable_hspf')
        enable_qpath = config['routing.t1'].getint('enable_qpath')
        enable_qleap = config['routing.t1'].getint('enable_qleap')
        enable_algs = (enable_hspf, enable_qpath, enable_qleap)

        verbose = config['routing.t1'].getboolean('verbose')
        show_plot = config['routing.t1'].getboolean('show_plot')
        save_output = config['routing.t1'].getboolean('save_output')

    class T2:
        graph_fidelity_file = config['routing.t2'].get('graph_fidelity_file')
        output_file = config['routing.t2'].get('output_file')
        topology_nodes_file = config['routing.t2'].get('topology_nodes_file')
        topology_edges_file = config['routing.t2'].get('topology_edges_file')

        count = config['routing.t2'].getint('t2_count')

        x_start = config['routing.t2'].getint('t2_x_start')
        x_end = config['routing.t2'].getint('t2_x_end')
        x_step = config['routing.t2'].getint('t2_x_step')
        x = np.arange(x_start, x_end, x_step)

        topology_fidelity_mode = config['routing.t2'].getint('t2_topology_fidelity_mode')
        nrof_requests = config['routing.t2'].getint('t2_nrof_requests')
        link_capacity = config['routing.t2'].getint('t2_link_capacity')
        alg1_mode = config['routing.t2'].getint('t2_alg1_mode')
        req_fth = config['routing.t2'].getfloat('t2_req_fth')
        random_topology = config['routing.t2'].getint('t2_random_topology')
        random_topology_mode = config['routing.t2'].getint('t2_random_topology_mode')
        random_topology_nodes_num = config['routing.t2'].getint('t2_random_topology_nodes_num')

        enable_hspf = config['routing.t2'].getint('enable_hspf')
        enable_qpath = config['routing.t2'].getint('enable_qpath')
        enable_qleap = config['routing.t2'].getint('enable_qleap')
        enable_algs = (enable_hspf, enable_qpath, enable_qleap)

        verbose = config['routing.t2'].getboolean('verbose')
        show_plot = config['routing.t2'].getboolean('show_plot')
        save_output = config['routing.t2'].getboolean('save_output')

    class T3:
        graph_fidelity_file = config['routing.t3'].get('graph_fidelity_file')
        output_file = config['routing.t3'].get('output_file')
        topology_nodes_file = config['routing.t3'].get('topology_nodes_file')
        topology_edges_file = config['routing.t3'].get('topology_edges_file')
        sd_pair_record_save_name = config['routing.t3'].get('sd_pair_record_save_name')

        count = config['routing.t3'].getint('t3_count')

        x_start = config['routing.t3'].getfloat('t3_x_start')
        x_end = config['routing.t3'].getfloat('t3_x_end')
        x_step = config['routing.t3'].getfloat('t3_x_step')
        x = np.arange(x_start, x_end, x_step)

        sumreq = config['routing.t3'].getint('t3_sumreq')
        link_capacity = config['routing.t3'].getint('t3_link_capacity')
        norfSD_Pair = config['routing.t3'].getint('t3_norfSD_Pair')
        pathselection = config['routing.t3'].getint('t3_pathselection')
        topology_fidelity_mode = config['routing.t3'].getint('t3_topology_fidelity_mode')
        read_random_SDpair = config['routing.t3'].getint('t3_read_random_SDpair')

        random_topology = config['routing.t3'].getint('t3_random_topology')
        random_topology_mode = config['routing.t3'].getint('t3_random_topology_mode')
        random_topology_nodes_num = config['routing.t3'].getint('t3_random_topology_nodes_num')

        use_jp_topology = config['routing'].getboolean('use_jp_topology')
        alpha_star = config['routing.t3'].getfloat('t3_alpha_star')
        beta_star = config['routing.t3'].getfloat('t3_beta_star')
        alpha_mode = config['routing.t3'].get('t3_alpha_mode')
        beta_mode = config['routing.t3'].get('t3_beta_mode')

        alpha = alpha_star if alpha_mode == 'const' else (
            alpha_star / (JP_EDGES * 2) if use_jp_topology else alpha_star / (US_EDGES * 2)
        )
        beta = beta_star if beta_mode == 'const' else (
            beta_star / (JP_EDGES * link_capacity) if use_jp_topology else beta_star / (US_EDGES * link_capacity)
        )

        enable_hspf = config['routing.t3'].getint('enable_hspf')
        enable_qpath = config['routing.t3'].getint('enable_qpath')
        enable_qleap = config['routing.t3'].getint('enable_qleap')
        enable_algs = (enable_hspf, enable_qpath, enable_qleap)

        verbose = config['routing.t3'].getboolean('verbose')
        show_plot = config['routing.t3'].getboolean('show_plot')
        save_output = config['routing.t3'].getboolean('save_output')

    class T4:
        graph_fidelity_file = config['routing.t4'].get('graph_fidelity_file')
        output_file = config['routing.t4'].get('output_file')
        topology_nodes_file = config['routing.t4'].get('topology_nodes_file')
        topology_edges_file = config['routing.t4'].get('topology_edges_file')
        sd_pair_record_save_name = config['routing.t4'].get('sd_pair_record_save_name')

        count = config['routing.t4'].getint('t4_count')

        x_start = config['routing.t4'].getint('t4_x_start')
        x_end = config['routing.t4'].getint('t4_x_end')
        x_step = config['routing.t4'].getint('t4_x_step')
        x = np.arange(x_start, x_end, x_step)

        sumreq = config['routing.t4'].getint('t4_sumreq')
        link_capacity = config['routing.t4'].getint('t4_link_capacity')
        req_fth = config['routing.t4'].getfloat('t4_req_fth')
        sdnum = config['routing.t4'].getint('t4_sdnum')
        pathselection = config['routing.t4'].getint('t4_pathselection')
        topology_fidelity_mode = config['routing.t4'].getint('t4_topology_fidelity_mode')
        read_random_SDpair = config['routing.t4'].getint('t4_read_random_SDpair')

        random_topology = config['routing.t4'].getint('t4_random_topology')
        random_topology_mode = config['routing.t4'].getint('t4_random_topology_mode')
        random_topology_nodes_num = config['routing.t4'].getint('t4_random_topology_nodes_num')

        use_jp_topology = config['routing'].getboolean('use_jp_topology')
        alpha_star = config['routing.t4'].getfloat('t4_alpha')
        beta_star = config['routing.t4'].getfloat('t4_beta')
        alpha_mode = config['routing.t4'].get('t4_alpha_mode')
        beta_mode = config['routing.t4'].get('t4_beta_mode')

        alpha = alpha_star if alpha_mode == 'const' else (
            alpha_star / (JP_EDGES * 2) if use_jp_topology else alpha_star / (US_EDGES * 2)
        )
        beta = beta_star if beta_mode == 'const' else (
            beta_star / (JP_EDGES * link_capacity) if use_jp_topology else beta_star / (US_EDGES * link_capacity)
        )

        enable_hspf = config['routing.t4'].getint('enable_hspf')
        enable_qpath = config['routing.t4'].getint('enable_qpath')
        enable_qleap = config['routing.t4'].getint('enable_qleap')
        enable_algs = (enable_hspf, enable_qpath, enable_qleap)

        verbose = config['routing.t4'].getboolean('verbose')
        show_plot = config['routing.t4'].getboolean('show_plot')
        save_output = config['routing.t4'].getboolean('save_output')

    class T5:
        graph_fidelity_file = config['routing.t5'].get('graph_fidelity_file')
        output_file = config['routing.t5'].get('output_file')
        sd_pair_record_save_name = config['routing.t5'].get('sd_pair_record_save_name')

        count = config['routing.t5'].getint('t5_count')

        x_start = config['routing.t5'].getint('t5_x_start')
        x_end = config['routing.t5'].getint('t5_x_end')
        x = np.arange(x_start, x_end, 1)

        topology_fidelity_mode = config['routing.t5'].getint('t5_topology_fidelity_mode')
        fth = config['routing.t5'].getfloat('t5_fth')
        sumreq = config['routing.t5'].getint('t5_sumreq')
        link_capacity = config['routing.t5'].getint('t5_link_capacity')
        read_mode = config['routing.t5'].getint('t5_read_mode')
        pathselection = config['routing.t5'].getint('t5_pathselection')

        use_jp_topology = config['routing'].getboolean('use_jp_topology')
        alpha_star = config['routing.t5'].getfloat('t5_alpha')
        beta_star = config['routing.t5'].getfloat('t5_beta')
        alpha_mode = config['routing.t5'].get('t5_alpha_mode')
        beta_mode = config['routing.t5'].get('t5_beta_mode')

        alpha = alpha_star if alpha_mode == 'const' else (
            alpha_star / (JP_EDGES * 2) if use_jp_topology else alpha_star / (US_EDGES * 2)
        )
        beta = beta_star if beta_mode == 'const' else (
            beta_star / (JP_EDGES * link_capacity) if use_jp_topology else beta_star / (US_EDGES * link_capacity)
        )

        enable_hspf = config['routing.t5'].getint('enable_hspf')
        enable_qpath = config['routing.t5'].getint('enable_qpath')
        enable_qleap = config['routing.t5'].getint('enable_qleap')
        enable_algs = (enable_hspf, enable_qpath, enable_qleap)

        verbose = config['routing.t5'].getboolean('verbose')
        show_plot = config['routing.t5'].getboolean('show_plot')
        save_output = config['routing.t5'].getboolean('save_output')

    class T6:
        graph_fidelity_file = config['routing.t6'].get('graph_fidelity_file')
        output_file = config['routing.t6'].get('output_file')
        topology_nodes_file = config['routing.t6'].get('topology_nodes_file')
        topology_edges_file = config['routing.t6'].get('topology_edges_file')
        sd_pair_record_save_name = config['routing.t6'].get('sd_pair_record_save_name')

        count = config['routing.t6'].getint('t6_count')

        x_start = config['routing.t6'].getfloat('t6_x_start')
        x_end = config['routing.t6'].getfloat('t6_x_end')
        x_step = config['routing.t6'].getfloat('t6_x_step')
        x = np.arange(x_start, x_end, x_step)

        sumreq = config['routing.t6'].getint('t6_sumreq')
        link_capacity = config['routing.t6'].getint('t6_link_capacity')
        norfSD_Pair = config['routing.t6'].getint('t6_norfSD_Pair')
        SDselection = config['routing.t6'].getint('t6_sdselection')
        pathselection = config['routing.t6'].getint('t6_pathselection')
        topology_fidelity_mode = config['routing.t6'].getint('t6_topology_fidelity_mode')
        read_random_SDpair = config['routing.t6'].getint('t6_read_random_SDpair')

        random_topology = config['routing.t6'].getint('t6_random_topology')
        random_topology_mode = config['routing.t6'].getint('t6_random_topology_mode')
        random_topology_nodes_num = config['routing.t6'].getint('t6_random_topology_nodes_num')

        use_jp_topology = config['routing'].getboolean('use_jp_topology')
        alpha_star = config['routing.t6'].getfloat('t6_alpha')
        beta_star = config['routing.t6'].getfloat('t6_beta')
        alpha_mode = config['routing.t6'].get('t6_alpha_mode')
        beta_mode = config['routing.t6'].get('t6_beta_mode')

        alpha = alpha_star if alpha_mode == 'const' else (
            alpha_star / (JP_EDGES * 2) if use_jp_topology else alpha_star / (US_EDGES * 2)
        )
        beta = beta_star if beta_mode == 'const' else (
            beta_star / (JP_EDGES * link_capacity) if use_jp_topology else beta_star / (US_EDGES * link_capacity)
        )

        enable_hspf = config['routing.t6'].getint('enable_hspf')
        enable_qpath = config['routing.t6'].getint('enable_qpath')
        enable_qleap = config['routing.t6'].getint('enable_qleap')
        enable_algs = (enable_hspf, enable_qpath, enable_qleap)

        verbose = config['routing.t6'].getboolean('verbose')
        show_plot = config['routing.t6'].getboolean('show_plot')
        save_output = config['routing.t6'].getboolean('save_output')

    class QFind:
        graph_fidelity_file = config['routing.qfind'].get('graph_fidelity_file')
        output_dir = config['routing.qfind'].get('output_dir')
        topology_nodes_file = config['routing.qfind'].get('topology_nodes_file')
        topology_edges_file = config['routing.qfind'].get('topology_edges_file')

        x_start = config['routing.qfind'].getfloat('x_start')
        x_end = config['routing.qfind'].getfloat('x_end')
        x_step = config['routing.qfind'].getfloat('x_step')
        x = np.arange(x_start, x_end, x_step)

        count = config['routing.qfind'].getint('count')
        nrof_requests = config['routing.qfind'].getint('nrof_requests')
        hops = config['routing.qfind'].getint('hops')
        topology_fidelity_mode = config['routing.qfind'].getint('topology_fidelity_mode')
        link_capacity = config['routing.qfind'].getint('link_capacity')
        random_topology = config['routing.qfind'].getint('random_topology')
        random_topology_mode = config['routing.qfind'].getint('random_topology_mode')
        random_topology_nodes_num = config['routing.qfind'].getint('random_topology_nodes_num')

        enable_hspf = config['routing.qfind'].getint('enable_hspf')
        enable_qpath = config['routing.qfind'].getint('enable_qpath')
        # always enable Q-FIND
        enable_algs = (enable_hspf, enable_qpath, 1)

        verbose = config['routing.qfind'].getboolean('verbose')
        show_plot = config['routing.qfind'].getboolean('show_plot')
        save_output = config['routing.qfind'].getboolean('save_output')
