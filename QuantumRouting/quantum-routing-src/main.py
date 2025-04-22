import qec
import config
import routing.t1
import routing.t2
import routing.t3
import routing.t4
import routing.t5
import routing.t6
import routing.qfind


def run_qec():
    return qec.gen_qec_fidelity(
        filename_input=config.QEC.input_file,
        filename_output1=config.QEC.output_QEC_file,
        filename_output2=config.QEC.output_noisy_file,
        verbose=config.QEC.verbose,
        show_err_plot=config.QEC.show_err_plot,
        save_output=config.QEC.save_output
    )


def run_t1():
    return routing.t1.SingleSdFth(
        fidelity_file=config.Routing.T1.graph_fidelity_file,
        output_file=config.Routing.T1.output_file,
        topology_nodes_file=config.Routing.T1.topology_nodes_file,
        topology_edges_file=config.Routing.T1.topology_edges_file,
        count=config.Routing.T1.count,
        x=config.Routing.T1.x,
        nrof_requests=config.Routing.T1.nrof_requests,
        link_capacity=config.Routing.T1.link_capacity,
        topology_fidelity_mode=config.Routing.T1.topology_fidelity_mode,
        random_topology=config.Routing.T1.random_topology,
        random_topology_mode=config.Routing.T1.random_topology_mode,
        random_topology_nodes_num=config.Routing.T1.random_topology_nodes_num,
        enable_algs=config.Routing.T1.enable_algs,
        alg1_mode=config.Routing.T1.alg1_mode,
        verbose=config.Routing.T1.verbose,
        show_plot=config.Routing.T1.show_plot,
        save_output=config.Routing.T1.save_output
    )


def run_t2():
    return routing.t2.SingleSdC(
        fidelity_file=config.Routing.T2.graph_fidelity_file,
        output_file=config.Routing.T2.output_file,
        topology_nodes_file=config.Routing.T2.topology_nodes_file,
        topology_edges_file=config.Routing.T2.topology_edges_file,
        count=config.Routing.T2.count,
        x=config.Routing.T2.x,
        nrof_requests=config.Routing.T2.nrof_requests,
        link_capacity=config.Routing.T2.link_capacity,
        reqf=config.Routing.T2.req_fth,
        topology_fidelity_mode=config.Routing.T2.topology_fidelity_mode,
        random_topology=config.Routing.T2.random_topology,
        random_topology_mode=config.Routing.T2.random_topology_mode,
        random_topology_nodes_num=config.Routing.T2.random_topology_nodes_num,
        enable_algs=config.Routing.T2.enable_algs,
        alg1_mode=config.Routing.T2.alg1_mode,
        verbose=config.Routing.T2.verbose,
        show_plot=config.Routing.T2.show_plot,
        save_output=config.Routing.T2.save_output
    )


def run_t3():
    return routing.t3.MultiSdFth(
        fidelity_file=config.Routing.T3.graph_fidelity_file,
        output_file=config.Routing.T3.output_file,
        topology_nodes_file=config.Routing.T3.topology_nodes_file,
        topology_edges_file=config.Routing.T3.topology_edges_file,
        sd_pair_record_save_name=config.Routing.T3.sd_pair_record_save_name,
        count=config.Routing.T3.count,
        x=config.Routing.T3.x,
        sumreq=config.Routing.T3.sumreq,
        link_capacity=config.Routing.T3.link_capacity,
        norfSD_Pair=config.Routing.T3.norfSD_Pair,
        topology_fidelity_mode=config.Routing.T3.topology_fidelity_mode,
        read_random_SDpair=config.Routing.T3.read_random_SDpair,
        random_topology=config.Routing.T3.random_topology,
        random_topology_mode=config.Routing.T3.random_topology_mode,
        random_topology_nodes_num=config.Routing.T3.random_topology_nodes_num,
        alpha=config.Routing.T3.alpha,
        beta=config.Routing.T3.beta,
        pathselect=config.Routing.T3.pathselection,
        enable_algs=config.Routing.T3.enable_algs,
        verbose=config.Routing.T3.verbose,
        show_plot=config.Routing.T3.show_plot,
        save_output=config.Routing.T3.save_output
    )


def run_t4():
    return routing.t4.MultiSdC(
        fidelity_file=config.Routing.T4.graph_fidelity_file,
        output_file=config.Routing.T4.output_file,
        topology_nodes_file=config.Routing.T4.topology_nodes_file,
        topology_edges_file=config.Routing.T4.topology_edges_file,
        sd_pair_record_save_name=config.Routing.T4.sd_pair_record_save_name,
        count=config.Routing.T4.count,
        x=config.Routing.T4.x,
        sumreq=config.Routing.T4.sumreq,
        link_capacity=config.Routing.T4.link_capacity,
        fth=config.Routing.T4.req_fth,
        sdnum=config.Routing.T4.sdnum,
        topology_fidelity_mode=config.Routing.T4.topology_fidelity_mode,
        read_random_SDpair=config.Routing.T4.read_random_SDpair,
        random_topology=config.Routing.T4.random_topology,
        random_topology_mode=config.Routing.T4.random_topology_mode,
        random_topology_nodes_num=config.Routing.T4.random_topology_nodes_num,
        alpha=config.Routing.T4.alpha,
        beta=config.Routing.T4.beta,
        pathselect=config.Routing.T4.pathselection,
        enable_algs=config.Routing.T4.enable_algs,
        verbose=config.Routing.T4.verbose,
        show_plot=config.Routing.T4.show_plot,
        save_output=config.Routing.T4.save_output
    )


def run_t5():
    return routing.t5.Sd(
        fidelity_file=config.Routing.T5.graph_fidelity_file,
        output_file=config.Routing.T5.output_file,
        sd_pair_save_name=config.Routing.T5.sd_pair_record_save_name,
        count=config.Routing.T5.count,
        x=config.Routing.T5.x,
        topology_fidelity_mode=config.Routing.T5.topology_fidelity_mode,
        fth=config.Routing.T5.fth,
        sumreq=config.Routing.T5.sumreq,
        link_capacity=config.Routing.T5.link_capacity,
        read_mode=config.Routing.T5.read_mode,
        alpha=config.Routing.T5.alpha,
        beta=config.Routing.T5.beta,
        enable_algs=config.Routing.T5.enable_algs,
        verbose=config.Routing.T5.verbose,
        show_plot=config.Routing.T5.show_plot,
        save_output=config.Routing.T5.save_output
    )


def run_t6():
    return routing.t6.MultiSdSecFth(
        fidelity_file=config.Routing.T6.graph_fidelity_file,
        output_file=config.Routing.T6.output_file,
        topology_nodes_file=config.Routing.T6.topology_nodes_file,
        topology_edges_file=config.Routing.T6.topology_edges_file,
        sd_pair_record_save_name=config.Routing.T6.sd_pair_record_save_name,
        count=config.Routing.T6.count,
        x=config.Routing.T6.x,
        sumreq=config.Routing.T6.sumreq,
        link_capacity=config.Routing.T6.link_capacity,
        norfSD_Pair=config.Routing.T6.norfSD_Pair,
        SDselection=config.Routing.T6.SDselection,
        topology_fidelity_mode=config.Routing.T6.topology_fidelity_mode,
        read_random_SDpair=config.Routing.T6.read_random_SDpair,
        random_topology=config.Routing.T6.random_topology,
        random_topology_mode=config.Routing.T6.random_topology_mode,
        random_topology_nodes_num=config.Routing.T6.random_topology_nodes_num,
        alpha=config.Routing.T6.alpha,
        beta=config.Routing.T6.beta,
        pathselect=config.Routing.T6.pathselection,
        enable_algs=config.Routing.T6.enable_algs,
        verbose=config.Routing.T6.verbose,
        show_plot=config.Routing.T6.show_plot,
        save_output=config.Routing.T6.save_output
    )


def run_qfind():
    return routing.qfind.run_qfind(fidelity_file=config.Routing.QFind.graph_fidelity_file,
                                   output_dir=config.Routing.QFind.output_dir,
                                   topology_nodes_file=config.Routing.QFind.topology_nodes_file,
                                   topology_edges_file=config.Routing.QFind.topology_edges_file,
                                   count=config.Routing.QFind.count,
                                   x=config.Routing.QFind.x,
                                   nrof_requests=config.Routing.QFind.nrof_requests,
                                   hops=config.Routing.QFind.hops,
                                   link_capacity=config.Routing.QFind.link_capacity,
                                   topology_fidelity_mode=config.Routing.QFind.topology_fidelity_mode,
                                   random_topology=config.Routing.QFind.random_topology,
                                   random_topology_mode=config.Routing.QFind.random_topology_mode,
                                   random_topology_nodes_num=config.Routing.QFind.random_topology_nodes_num,
                                   enable_algs=config.Routing.QFind.enable_algs,
                                   verbose=config.Routing.QFind.verbose,
                                   show_plot=config.Routing.QFind.show_plot,
                                   save_output=config.Routing.QFind.save_output
                                   )


def main():
    # simulate QEC
    if config.QEC.enable:
        noisy_fidelity, qec_fidelity = run_qec()

    # run routing algorithms
    if config.Routing.enable_qfind:
        print('dir=', config.Routing.QFind.output_dir)
        qfind_output_dir = run_qfind()

    if config.Routing.enable_t1:
        t1_output_file = run_t1()

    if config.Routing.enable_t2:
        t2_output_file = run_t2()

    if config.Routing.enable_t3:
        t3_output_file = run_t3()

    if config.Routing.enable_t4:
        t4_output_file = run_t4()

    if config.Routing.enable_t5:
        t5_output_file = run_t5()

    if config.Routing.enable_t6:
        t6_output_file = run_t6()


if __name__ == '__main__':
    main()
