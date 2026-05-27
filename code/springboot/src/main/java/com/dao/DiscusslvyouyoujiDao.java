package com.dao;

import com.entity.DiscusslvyouyoujiEntity;
import com.baomidou.mybatisplus.mapper.BaseMapper;
import java.util.List;
import java.util.Map;
import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.plugins.pagination.Pagination;

import org.apache.ibatis.annotations.Param;
import com.entity.vo.DiscusslvyouyoujiVO;
import com.entity.view.DiscusslvyouyoujiView;


/**
 * 旅游游记评论表
 * 
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
public interface DiscusslvyouyoujiDao extends BaseMapper<DiscusslvyouyoujiEntity> {
	
	List<DiscusslvyouyoujiVO> selectListVO(@Param("ew") Wrapper<DiscusslvyouyoujiEntity> wrapper);
	
	DiscusslvyouyoujiVO selectVO(@Param("ew") Wrapper<DiscusslvyouyoujiEntity> wrapper);
	
	List<DiscusslvyouyoujiView> selectListView(@Param("ew") Wrapper<DiscusslvyouyoujiEntity> wrapper);

	List<DiscusslvyouyoujiView> selectListView(Pagination page,@Param("ew") Wrapper<DiscusslvyouyoujiEntity> wrapper);
	
	DiscusslvyouyoujiView selectView(@Param("ew") Wrapper<DiscusslvyouyoujiEntity> wrapper);
	

}
