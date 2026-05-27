package com.dao;

import com.entity.DiscussyonghugonglveEntity;
import com.baomidou.mybatisplus.mapper.BaseMapper;
import java.util.List;
import java.util.Map;
import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.plugins.pagination.Pagination;

import org.apache.ibatis.annotations.Param;
import com.entity.vo.DiscussyonghugonglveVO;
import com.entity.view.DiscussyonghugonglveView;


/**
 * 用户攻略评论表
 * 
 * @author 
 * @email 
 * @date 2030-02-11 16:46:56
 */
public interface DiscussyonghugonglveDao extends BaseMapper<DiscussyonghugonglveEntity> {
	
	List<DiscussyonghugonglveVO> selectListVO(@Param("ew") Wrapper<DiscussyonghugonglveEntity> wrapper);
	
	DiscussyonghugonglveVO selectVO(@Param("ew") Wrapper<DiscussyonghugonglveEntity> wrapper);
	
	List<DiscussyonghugonglveView> selectListView(@Param("ew") Wrapper<DiscussyonghugonglveEntity> wrapper);

	List<DiscussyonghugonglveView> selectListView(Pagination page,@Param("ew") Wrapper<DiscussyonghugonglveEntity> wrapper);
	
	DiscussyonghugonglveView selectView(@Param("ew") Wrapper<DiscussyonghugonglveEntity> wrapper);
	

}
