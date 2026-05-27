package com.dao;

import com.entity.DiscussyouwangonglveEntity;
import com.baomidou.mybatisplus.mapper.BaseMapper;
import java.util.List;
import java.util.Map;
import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.plugins.pagination.Pagination;

import org.apache.ibatis.annotations.Param;
import com.entity.vo.DiscussyouwangonglveVO;
import com.entity.view.DiscussyouwangonglveView;


/**
 * 游玩攻略评论表
 * 
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
public interface DiscussyouwangonglveDao extends BaseMapper<DiscussyouwangonglveEntity> {
	
	List<DiscussyouwangonglveVO> selectListVO(@Param("ew") Wrapper<DiscussyouwangonglveEntity> wrapper);
	
	DiscussyouwangonglveVO selectVO(@Param("ew") Wrapper<DiscussyouwangonglveEntity> wrapper);
	
	List<DiscussyouwangonglveView> selectListView(@Param("ew") Wrapper<DiscussyouwangonglveEntity> wrapper);

	List<DiscussyouwangonglveView> selectListView(Pagination page,@Param("ew") Wrapper<DiscussyouwangonglveEntity> wrapper);
	
	DiscussyouwangonglveView selectView(@Param("ew") Wrapper<DiscussyouwangonglveEntity> wrapper);
	

}
